# GiftAbled Final Agentic AI Exit Assessment — PDF Knowledge Assistant
**Name:** Moin Kausar Shaikh  
**Project Title:** PDF Knowledge Assistant (Option 1 — RAG)  
**GitHub:** https://github.com/moinshaikh6872

## Repository Structure
- `Assessment_Answers.md` — Completed answers for Sections A, B, C, D (write-up), and E
- `Project/source_code/PDF_Knowledge_Assistant_Colab.ipynb` — Google Colab notebook prototype
- `Project/source_code/app.py` — Streamlit web app prototype
- `Project/requirements.txt` — Python dependencies
- `Architecture_Diagram/architecture.md` — Mermaid & ASCII workflow diagrams
- `Screenshots/` — Output screenshots (2 answered Q&As + 1 unsupported refusal)
- `AI_Usage_Log.md` — Transparent AI usage disclosure log
- `References.md` — Official documentation references

## Run in Google Colab
1. Open `Project/source_code/PDF_Knowledge_Assistant_Colab.ipynb` in Google Colab.
2. Add your `GEMINI_API_KEY` in Colab Secrets (or enter it when prompted).
3. Run all cells and upload `GIFTABLED_FOUNDATION.pdf` (or any PDF).

## Run Streamlit App Locally
```bash
pip install -r Project/requirements.txt
streamlit run Project/source_code/app.py
```
