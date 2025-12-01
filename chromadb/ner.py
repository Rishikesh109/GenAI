import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model (offline)
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# Initialize Chroma with in-memory DB
client = chromadb.Client()

collection = client.get_or_create_collection(
    name="docs",
)

def embed(texts):
    return embedder.encode(texts).tolist()

# Add documents
docs = [
    "Python is a high-level programming language.",
    "Java is used for enterprise applications.",
]
collection.add(
    documents=docs,
    embeddings=embed(docs),
    ids=["1", "2"]
)

# Query
query = "Tell me about Python"
results = collection.query(
    query_embeddings=embed([query]),
    n_results=2
)

print(results)
