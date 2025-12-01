import chromadb
from chromadb.utils import embedding_functions

# Initialize client
client = chromadb.Client()

# Create embedding function
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create or get collection
collection = client.create_collection(name="books", embedding_function=embedding_function)

# Add more book summaries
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

# Query the collection
results = collection.query(
    # query_texts=["A mystery story with detectives."],p
    query_texts=["love"],
    n_results=3  # Top 3 results
)

# Display results clearly
for i, doc in enumerate(results['documents'][0]):
    print(f"Rank {i+1}: {doc}")