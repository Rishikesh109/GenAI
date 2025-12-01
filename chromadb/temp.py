import chromadb
from chromadb.utils import embedding_functions
import random

# Initialize client
client = chromadb.Client()

# Embedding function
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Define a temperature variable
temperature = 0.8  # range: 0.0 (precise) → 1.0 (more creative/random)

# Create or get collection
collection = client.get_or_create_collection(
    name="books",
    embedding_function=embedding_function
)

# Add book summaries
collection.add(
    documents=[
        "A detective solves crimes in London.",
        "A romance about two lovers in Paris.",
        "A sci-fi adventure on Mars.",
        "A fantasy tale about dragons and magic kingdoms.",
        "A detective uncovers a secret society behind city murders.",
        "A young wizard discovers his powers and saves his world.",
        "A historical novel set during World War II.",
        "A thrilling mystery where a journalist investigates a missing person case.",
        "A love story that blooms during a summer vacation.",
        "An astronaut fights to survive alone on an alien planet."
    ],
    ids=[
        "book1", "book2", "book3", "book4", "book5",
        "book6", "book7", "book8", "book9", "book10"
    ]
)

# Query
results = collection.query(
    query_texts=["mystery"],
    n_results=5
)

# Get documents
docs = results['documents'][0]

# --- Temperature Simulation ---
# Lower temperature → top results only
# Higher temperature → add some randomness
if temperature < 0.3:
    selected = docs[:2]
elif temperature < 0.7:
    selected = docs[:3]
else:
    selected = random.sample(docs, min(3, len(docs)))

# Display output with style based on temperature
print(f"\n🔥 Custom Results for query 'love' (temperature={temperature}):\n")
for i, doc in enumerate(selected, start=1):
    if temperature >= 0.7:
        # More creative tone
        print(f"✨ Option {i}: {doc} — sounds heartwarming and full of emotion!")
    elif temperature >= 0.4:
        # Balanced tone
        print(f"💡 Match {i}: {doc}")
    else:
        # Precise / factual
        print(f"🎯 Top Match {i}: {doc}")
