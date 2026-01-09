import sqlite3, json, csv

DB = "data/search.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY,
            source TEXT,
            filename TEXT,
            content TEXT,
            embedding BLOB
        )
    """)
    conn.commit()
    conn.close()

def insert_chunk(source, filename, content, embedding):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute(
        "INSERT INTO chunks (source, filename, content, embedding) VALUES (?, ?, ?, ?)",
        (source, filename, content, embedding)
    )
    conn.commit()
    conn.close()

def fetch_chunks():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM chunks")
    rows = c.fetchall()
    conn.close()
    return rows

def export_csv_json():
    rows = fetch_chunks()
    with open("data/index.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id","source","filename","content"])
        for r in rows:
            writer.writerow(r[:4])

    with open("data/index.json", "w", encoding="utf-8") as f:
        json.dump(
            [{"id":r[0],"source":r[1],"filename":r[2],"content":r[3]} for r in rows],
            f, indent=2
        )
