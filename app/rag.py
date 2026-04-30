import chromadb
from sentence_transformers import SentenceTransformer

CHROMA_COLLECTION = "retail_policy_docs"

class RetailRAG:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.get_or_create_collection(CHROMA_COLLECTION)
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

    def chunk_text(self, text: str, chunk_size: int = 400):
        words = text.split()
        return [
            " ".join(words[i:i + chunk_size])
            for i in range(0, len(words), chunk_size)
        ]

    def ingest_file(self, file_path: str):
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        chunks = self.chunk_text(text)

        for idx, chunk in enumerate(chunks):
            embedding = self.embedder.encode(chunk).tolist()
            self.collection.add(
                ids=[f"chunk-{idx}"],
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[{"source": file_path}]
            )

    def retrieve(self, query: str, top_k: int = 3):
        query_embedding = self.embedder.encode(query).tolist()
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        return results["documents"][0]