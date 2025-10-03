import chromadb
from sentence_transformers import SentenceTransformer
import config

class NewsQueryEngine:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=config.VECTOR_DB_PATH)
        self.collection = self.client.get_collection(name=config.VECTOR_DB_COLLECTION_NAME)
        self.model = SentenceTransformer(config.EMBEDDING_MODEL)

    def search(self, query, n_results=1):
        query_embedding = self.model.encode([query])
        results = self.collection.query(query_embeddings=query_embedding.tolist(), n_results=n_results)
        return results['documents'][0]