# GiftAbled Foundation — Final Agentic AI Exit Assessment
**Name:** Moin Kausar Shaikh  
**Selected Mini Project:** Option 1 — PDF Knowledge Assistant  

## Section A – AI and Technical Fundamentals (15 Marks)
### Q1. Machine Learning
Supervised Learning — Multi-class Text Classification (Positive, Negative, Neutral). Using labeled reviews (e.g., 70–80% train, 20–30% test), TF-IDF + Logistic Regression / Naive Bayes provides a fast, interpretable baseline for 1,000 reviews; pre-trained transformers can handle sarcasm/nuance better.

### Q2. Large Language Models
An LLM is a Transformer-based deep learning model trained on large text corpora to understand and generate human language. It acts as an on-demand tutor—breaking complex topics into simple language with analogies (e.g., explaining SQL `INNER JOIN` vs `LEFT JOIN` using students and library books).

### Q3. Prompt Engineering
- **Role:** Act as a beginner-friendly computer science tutor.
- **Task:** Explain AI, how it differs from rule-based programming, and give 3 everyday applications.
- **Context:** I am a college student with no ML background preparing for an introductory seminar.
- **Expected Output:** Simple language, under 300 words, headings + bullets, plus one short analogy.

### Q4. Embeddings and RAG
Recommend a **RAG-based chatbot**. Unlike a plain chatbot that relies only on pre-training and may hallucinate, RAG embeds the 500 PDFs in a vector database, retrieves relevant chunks per question, and generates grounded answers with source citations.

### Q5. Agentic AI
A chatbot mainly replies to single prompts with text; an AI agent plans, calls external tools, observes results, and iterates across multiple steps (e.g., an Automated Study Planner Agent reading a syllabus PDF, scheduling study blocks on a calendar, generating quizzes, and adjusting the plan from quiz scores).

## Section B – Real-World Problem Solving (20 Marks)
### Q6. Customer Feedback Analysis
1. **Data:** Review text, star rating, timestamp, product/category ID, channel (anonymized).
2. **Approach:** Hybrid pipeline—cleaning, sentiment classification (TF-IDF + Logistic Regression or transformer), and LLM/topic extraction for recurring complaints.
3. **Output:** Dashboard showing sentiment breakdown, top likes/dislikes, complaint clusters with quotes, trends, and recommendations.
4. **Validation:** Manual audit of 100–200 sampled reviews, precision/recall/F1 checks, and quote verification.

### Q7. College Knowledge Assistant
Document ingestion -> `pypdf`/PyMuPDF parsing -> overlapping chunking with metadata -> embeddings -> FAISS/ChromaDB vector database -> LangChain/LlamaIndex retrieval -> Gemini API with strict grounding prompt -> Streamlit/FastAPI UI with page citations.

### Q8. AI Hallucination Problem
1. Strict RAG grounding with document/page citations.
2. Cosine similarity threshold + safe refusal message.
3. `temperature=0.0` with explicit anti-hallucination system prompt.
4. Evaluation test set + human-in-the-loop feedback button.

### Q9. Choosing the Right AI Approach
- **Scenario A (Company PDFs):** RAG + Prompt Engineering.
- **Scenario B (Consistent support tone/format):** Prompt Engineering + Fine-tuning (if strict style at scale is needed).
- **Scenario C (Live weather API):** Tool Calling + Prompt Engineering.

## Section C – GenAI and Agentic AI Application Design (20 Marks)
### Q10. Design an AI Teaching Assistant
See `Architecture_Diagram/architecture.md`. Includes Student UI, Agent Orchestrator, RAG Search Tool (Embeddings + Chroma/FAISS), Quiz Generator Tool, Answer Evaluator Tool, and Feedback/Next-Topic Recommender. Accessibility: screen-reader semantics, keyboard navigation, TTS/STT, high-contrast/adjustable fonts, and Easy-Read explanations.

### Q11. Debugging an AI Agent
Causes: vague tool descriptions/missing stop condition, empty/unhelpful tool output, or missing tool-output memory. Fixes: hard `max_iterations` cap, clearer tool descriptions/status strings, and duplicate-call blocking with structured logging.

### Q12. Choosing a Fine-Tuning Approach
Recommend **QLoRA**. Unlike Full Fine-tuning (very high VRAM) and LoRA (moderate VRAM), QLoRA quantizes the frozen base model to 4-bit precision and trains small LoRA adapters on top—fitting limited GPU budgets while keeping strong accuracy.

## Section D – Practical Mini Project (30 Marks)
Option 1 — **PDF Knowledge Assistant**. See `Project/source_code/PDF_Knowledge_Assistant_Colab.ipynb`, `Project/source_code/app.py`, `Project/README.md`, and `Architecture_Diagram/architecture.md`.

## Section E – Reflection and AI Usage Disclosure (15 Marks)
### Q13. Problem-Solving Journey
Started from the need for grounded, cited answers without hallucination; moved from stuffing full PDFs into a prompt to chunked FAISS RAG; overcame page-tracking and out-of-scope refusals with metadata dicts, similarity thresholding (`0.25`), and `temperature=0.0`. Next week: multi-PDF support, OCR fallback, and automated recall evaluation.

### Q14. AI Usage Disclosure
See `AI_Usage_Log.md` for the full disclosure table and prompts.

### Q15. Understanding and Ownership
Best understood: end-to-end RAG flow. Most difficult: tuning similarity thresholds for paraphrases vs unrelated queries. Can explain architecture without AI. Learned to verify outputs and use deterministic guardrails. Debugging starts at stack trace -> env/packages -> API key -> PDF text extraction -> similarity scores.
