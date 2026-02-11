
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

client = QdrantClient(url="http://qdrant:6333")
embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def ingest(text):
    emb = embedder.encode([text])[0].tolist()
    client.recreate_collection("ocr_rag", vectors_config={"size": len(emb), "distance": "Cosine"})
    client.upsert("ocr_rag", [{"id": hash(text), "vector": emb, "payload": {"text": text}}])
