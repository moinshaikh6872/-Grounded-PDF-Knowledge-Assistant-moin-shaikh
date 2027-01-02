import os
import faiss
import streamlit as st
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from google import genai
from google.genai import types

st.set_page_config(page_title="PDF Knowledge Assistant", layout="centered")
st.title("PDF Knowledge Assistant")
st.caption("Ask questions strictly grounded in your uploaded PDF.")

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150
TOP_K = 3
SIMILARITY_THRESHOLD = 0.25


@st.cache_resource
def load_embedder():
    return SentenceTransformer("all-MiniLM-L6-v2")


def extract_and_chunk(uploaded_file):
    reader = PdfReader(uploaded_file)
    chunks = []
    for page_num, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if not text:
            continue
        start = 0
        while start < len(text):
            end = start + CHUNK_SIZE
            chunk_text = text[start:end].strip()
            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "page": page_num,
                    "source": uploaded_file.name,
                })
            start += CHUNK_SIZE - CHUNK_OVERLAP
    return chunks


def build_index(chunks, embedder):
    texts = [c["text"] for c in chunks]
    embeddings = embedder.encode(texts, normalize_embeddings=True).astype("float32")
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    return index


def retrieve(query, index, chunks, embedder, top_k=TOP_K):
    q_vec = embedder.encode([query], normalize_embeddings=True).astype("float32")
    scores, indices = index.search(q_vec, top_k)
    results = []
    for score, idx in zip(scores[0], indices[0]):
        if idx != -1:
            results.append((float(score), chunks[idx]))
    return results


def answer_question(query, retrieved, api_key):
    if not retrieved or retrieved[0][0] < SIMILARITY_THRESHOLD:
        return "I could not find this information in the provided document.", []

    context_blocks = [
        f"[Page {item['page']}] {item['text']}" for _, item in retrieved
    ]
    context_text = "\n\n".join(context_blocks)

    system_prompt = (
        "You are a strict PDF Knowledge Assistant. Answer the user's question "
        "ONLY using the provided document excerpts. Include the page number(s) "
        "you used (e.g., [Page 2]). If the answer is not in the excerpts, reply "
        "exactly: 'I could not find this information in the provided document.'"
    )

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Context:\n{context_text}\n\nQuestion: {query}",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.0,
        ),
    )
    return response.text, retrieved


api_key = st.sidebar.text_input(
    "Gemini API Key",
    type="password",
    value=os.getenv("GEMINI_API_KEY", ""),
)
uploaded_file = st.file_uploader("Upload a PDF document", type=["pdf"])

if uploaded_file:
    if st.session_state.get("indexed_file") != uploaded_file.name:
        with st.spinner("Indexing PDF..."):
            embedder = load_embedder()
            chunks = extract_and_chunk(uploaded_file)
            if not chunks:
                st.error("No readable text found in this PDF (it may be scanned).")
                st.stop()
            st.session_state["chunks"] = chunks
            st.session_state["index"] = build_index(chunks, embedder)
            st.session_state["indexed_file"] = uploaded_file.name
        st.success(f"Indexed {len(chunks)} chunks from **{uploaded_file.name}**.")

    question = st.text_input("Ask a question about this PDF:")
    if st.button("Get Answer") and question:
        if not api_key:
            st.warning("Please enter your Gemini API key in the sidebar.")
        else:
            with st.spinner("Searching and generating answer..."):
                embedder = load_embedder()
                hits = retrieve(
                    question,
                    st.session_state["index"],
                    st.session_state["chunks"],
                    embedder,
                )
                answer, sources = answer_question(question, hits, api_key)

            st.subheader("Answer")
            st.write(answer)

            if sources:
                with st.expander("View retrieved source chunks"):
                    for score, item in sources:
                        st.markdown(
                            f"**{item['source']} — Page {item['page']}** "
                            f"(similarity: `{score:.2f}`)"
                        )
                        st.write(item["text"])
