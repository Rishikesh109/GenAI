import chromadb
from chromadb.utils import embedding_functions

# Initialize Client
client = chromadb.Client()

# Embedding function
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create or load collection
collection = client.get_or_create_collection(
    name="AB_Items",
    embedding_function=embedding_function
)

# Combined A & B item list
items = [
    "Apple", "Airplane", "Arrow", "Ant", "Anchor", "Artist", "Axe",
    "Ambulance", "Avocado", "Astronaut", "Animal", "Android",
    "Alarm Clock", "Armchair", "Apron", "Aquarium", "Atom", "Album",
    "Arrowhead", "Antenna",

    "Ball", "Banana", "Bottle", "Bicycle", "Bed", "Book", "Bridge",
    "Bag", "Bus", "Butter", "Bread", "Bowl", "Battery", "Bell",
    "Brick", "Balloon", "Brush", "Box", "Button", "Bucket"
]

# Metadata for each item
metadatas = [
    {
        "item": item,
        "starts_with": item[0],
        "length": len(item)
    }
    for item in items
]

# Add items to collection
collection.add(
    documents=items,
    ids=[f"id_{i}" for i in range(len(items))],
    metadatas=metadatas
)

# Query the collection
results = collection.query(
    query_texts=["time"],
    n_results=5
)

print("\nTop Matches:\n")
print(results)
