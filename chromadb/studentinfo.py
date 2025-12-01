import sqlite3
import numpy as np
from sentence_transformers import SentenceTransformer

# ------------------------------
# Load embedding model
# ------------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")  # 384-dim embeddings

# Your text data
student_info = """
Alexandra Thompson, a 19-year-old computer science sophomore with a 3.7 GPA,
is a member of the programming and chess clubs who enjoys pizza, swimming, and hiking
in her free time in hopes of working at a tech company after graduating from the University of Washington.
"""

club_info = """
The university chess club provides an outlet for students to come together and enjoy playing
the classic strategy game of chess. Members of all skill levels are welcome, from beginners learning
the rules to experienced tournament players. The club typically meets a few times per week to play casual games,
participate in tournaments, analyze famous chess matches, and improve members' skills.
"""

university_info = """
The University of Washington, founded in 1861 in Seattle, is a public research university
with over 45,000 students across three campuses in Seattle, Tacoma, and Bothell.
As the flagship institution of the six public universities in Washington state,
UW encompasses over 500 buildings and 20 million square feet of space,
including one of the largest library systems in the world.
"""

# ------------------------------
# SQLite + vector extension
# ------------------------------
conn = sqlite3.connect("semantic.db")

conn.enable_load_extension(True)
conn.load_extension("./vec0.dll")  # <- Downloaded vector extension

# Create table
conn.execute("""
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY,
    name TEXT,
    embedding BLOB
);
""")

# Create vector index (cosine)
conn.execute("CREATE VIRTUAL TABLE IF NOT EXISTS docs_index USING vec0(embedding float[384]);")

# ------------------------------
# Helper to insert document + embedding
# ------------------------------
def add_document(doc_id, name, text):
    emb = model.encode(text, convert_to_numpy=True).astype(np.float32)
    conn.execute("INSERT OR REPLACE INTO documents VALUES (?, ?, ?);",
                 (doc_id, name, emb.tobytes()))
    conn.execute("INSERT OR REPLACE INTO docs_index(rowid, embedding) VALUES (?, ?);",
                 (doc_id, emb.tobytes()))
    conn.commit()

# Add data
add_document(1, "student_info", student_info)
add_document(2, "club_info", club_info)
add_document(3, "university_info", university_info)

print("Database ready.")

# ------------------------------
# Semantic search
# ------------------------------
query = input("Enter your search text: ")

query_emb = model.encode(query, convert_to_numpy=True).astype(np.float32)

# Perform vector search (top-2 cosine)
cur = conn.execute("""
SELECT rowid, distance FROM docs_index
WHERE embedding MATCH ?
ORDER BY distance LIMIT 2;
""", (query_emb.tobytes(),))

results = cur.fetchall()

print("\nTop Matches:")
for rowid, dist in results:
    name = conn.execute("SELECT name FROM documents WHERE id = ?", (rowid,)).fetchone()[0]
    print(f"- {name} (distance={dist})")
