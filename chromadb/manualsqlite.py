import sqlite3
import numpy as np

# ------------------------------
# SETUP: sample table + vectors
# ------------------------------
conn = sqlite3.connect(":memory:")

conn.execute("""
CREATE TABLE books_vectors (
    id        INTEGER PRIMARY KEY,
    title     TEXT NOT NULL,
    embedding BLOB NOT NULL
);
""")

def make_vec(value: float) -> bytes:
    return np.array([value] * 384, dtype=np.float32).tobytes()

# Sample book vectors
book1_emb = make_vec(0.10)
book2_emb = make_vec(0.80)
book3_emb = make_vec(0.14)

conn.executemany(
    "INSERT INTO books_vectors (id, title, embedding) VALUES (?, ?, ?)",
    [
        (1, "Book 1: Intro to AI",       book1_emb),
        (2, "Book 2: Cooking with Love", book2_emb),
        (3, "Book 3: Machine Learning",  book3_emb),
    ],
)
conn.commit()

# ------------------------------
# SEARCH: fake embedding for query
# ------------------------------
def fake_text_embedding(text: str) -> bytes:
    return np.array([0.15] * 384, dtype=np.float32).tobytes()

query_text = input("Enter your search text: ")
query_emb = fake_text_embedding(query_text)
query_vec = np.frombuffer(query_emb, dtype=np.float32)

# ------------------------------
# MANUAL VECTOR SEARCH (cosine similarity)
# ------------------------------
cur = conn.execute("SELECT id, title, embedding FROM books_vectors")
rows = cur.fetchall()

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

sims = []
for r in rows:
    vec = np.frombuffer(r[2], dtype=np.float32)
    sim = cosine_similarity(query_vec, vec)
    sims.append((r[0], r[1], sim))

# Sort by similarity and pick top-2
sims.sort(key=lambda x: x[2], reverse=True)
top2 = sims[:2]

print("Top-2 similar books:")
for t in top2:
    print((t[0], t[1]))
