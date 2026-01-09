from pathlib import Path
import PyPDF2, docx, json, pandas as pd
from core.embeddings import embed_text
from core.storage import insert_chunk, export_csv_json

def parse_file(path: Path):
    if path.suffix == ".txt":
        return path.read_text(errors="ignore")
    if path.suffix == ".pdf":
        reader = PyPDF2.PdfReader(str(path))
        return "\n".join(p.extract_text() or "" for p in reader.pages)
    if path.suffix == ".docx":
        doc = docx.Document(path)
        return "\n".join(p.text for p in doc.paragraphs)
    if path.suffix == ".csv":
        return pd.read_csv(path).to_string()
    if path.suffix == ".json":
        return json.dumps(json.load(open(path)), indent=2)
    return ""

def ingest_file(path: Path):
    text = parse_file(path)
    if not text.strip():
        return
    emb = embed_text(text)
    insert_chunk("file", path.name, text, emb)
    export_csv_json()
