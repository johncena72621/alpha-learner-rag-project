import json
import chromadb
from sentence_transformers import SentenceTransformer
import config

def build():
    print("Starting vector database build...")
    with open(config.TEXT_DATA_PATH, 'r') as f:
        documents = json.load(f)

    contents = [doc['content'] for doc in documents]
    metadatas = [{'date': doc['date']} for doc in documents]
    ids = [doc['id'] for doc in documents]

    print(f"Loading embedding model: {config.EMBEDDING_MODEL}...")
    model = SentenceTransformer(config.EMBEDDING_MODEL)
    embeddings = model.encode(contents)

    client = chromadb.PersistentClient(path=config.VECTOR_DB_PATH)
    collection = client.get_or_create_collection(name=config.VECTOR_DB_COLLECTION_NAME)

    collection.add(embeddings=embeddings.tolist(), documents=contents, metadatas=metadatas, ids=ids)
    print("✅ Vector database built and saved successfully!")

if __name__ == "__main__":
    build()