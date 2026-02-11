
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
client = QdrantClient(url="http://qdrant:6333")

def retrieve(query, top_k=5):
    vec = embedder.encode(query).tolist()
    return client.query_points("ocr_rag", vec, limit=top_k).points
