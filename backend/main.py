from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os, json, sqlite3

# ------------------------------
# FIXED IMPORTS (ABSOLUTE IMPORTS)
# ------------------------------
from backend.embeddings import Embedder
from backend.rag import load_index, retrieve, call_openai

app = FastAPI(title="MwalimuAI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------------
# FILE PATHS
# ------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(BASE_DIR, "..", "data", "sample_docs.json")
INDEX_PATH = os.path.join(BASE_DIR, "..", "data", "mwalimu_index.faiss")
DB_PATH = os.path.join(BASE_DIR, "..", "mwalimu.db")

# ------------------------------
# INITIALIZE EMBEDDER + INDEX
# ------------------------------
embedder = Embedder()
index_obj = None
ids_map = None

if os.path.exists(INDEX_PATH):
    index_obj, ids_map = load_index(INDEX_PATH)

# ------------------------------
# INIT DATABASE
# ------------------------------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            grade INTEGER,
            subject TEXT,
            topic TEXT,
            thumbs INTEGER,
            comment TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ------------------------------
# REQUEST MODEL
# ------------------------------
class GenerateRequest(BaseModel):
    grade: int
    subject: str
    topic: str
    language: str = "English"
    mode: str = "lesson"  # lesson | quiz | solution | translate

# ------------------------------
# GENERATE ROUTE
# ------------------------------
@app.post("/generate")
def generate(req: GenerateRequest):
    # No FAISS index → fallback to sample docs
    if index_obj is None:
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            docs = json.load(f)

        ctx = "\n\n".join([
            d["text"]
            for d in docs
            if d["grade"] == req.grade or d["subject"].lower() == req.subject.lower()
        ][:3])

    else:
        ids = retrieve(index_obj, ids_map, f"{req.grade} {req.subject} {req.topic}", embedder, top_k=3)
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            docs_all = json.load(f)
        id_map = {d["id"]: d for d in docs_all}
        ctx = "\n\n".join([id_map[i]["text"] for i in ids if i in id_map])

    # Build the prompt
    prompt = (
        f"Mode: {req.mode}\n"
        f"Grade: {req.grade}\n"
        f"Subject: {req.subject}\n"
        f"Topic: {req.topic}\n"
        f"Language: {req.language}\n"
        f"Context:\n{ctx}\n"
        "Generate the requested output."
    )

    result = call_openai(prompt)
    return {"prompt": prompt, "result": result}

# ------------------------------
# FEEDBACK ROUTE
# ------------------------------
@app.post("/feedback")
def feedback(item: dict):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        "INSERT INTO feedback (grade, subject, topic, thumbs, comment) VALUES (?, ?, ?, ?, ?)",
        (
            item.get("grade"),
            item.get("subject"),
            item.get("topic"),
            item.get("thumbs", 0),
            item.get("comment", ""),
        ),
    )
    conn.commit()
    conn.close()

    return {"status": "ok"}

# ------------------------------
# METRICS ROUTE
# ------------------------------
@app.get("/metrics")
def metrics():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT subject, COUNT(*), SUM(thumbs) FROM feedback GROUP BY subject")
    rows = c.fetchall()
    conn.close()
    return {"feedback_summary": rows}
