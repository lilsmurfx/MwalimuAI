# MwalimuAI — Extended (Streamlit + FastAPI + Dashboard + Render deploy)
MwalimuAI: Localized learning content for CBC (English / Swahili / Sheng).

This extended repo includes:
- Streamlit multipage app (teacher/student/admin views) in `streamlit_app/`
- FastAPI backend for RAG endpoints, feedback storage and simple admin APIs in `backend/`
- FAISS builder, embeddings, prompts, and sample data in `data/`
- PDF export utilities and examples
- Simple SQLite persistence for feedback & metrics
- Render deployment files (Procfile) — no Docker required

Run locally:
1. python -m venv venv
2. source venv/bin/activate (or venv\Scripts\activate on Windows)
3. pip install -r requirements.txt
4. Build index: python backend/faiss_builder.py --data data/sample_docs.json --index data/mwalimu_index.faiss
5. Start backend: uvicorn backend.main:app --reload --port 8000
6. Run Streamlit app: streamlit run streamlit_app/app.py
