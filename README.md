# CitePDF RAG — Grounded PDF Knowledge Assistant

**GiftAbled Foundation — Final Agentic AI Exit Assessment (Option 1)**  
**Author:** Moin Kausar Shaikh | **GitHub:** [github.com/moinshaikh6872](https://github.com/moinshaikh6872)

A lightweight Retrieval-Augmented Generation (RAG) assistant that answers questions strictly from uploaded PDF documents with page-level citations and safe refusals when information is missing.

## Tech Stack
- **PDF Parsing:** `pypdf`
- **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`)
- **Vector Search:** `FAISS` (`IndexFlatIP`)
- **LLM:** Google GenAI SDK (`gemini-3.5-flash-lite`, `temperature=0.0`)
- **Interface:** Google Colab & Streamlit
