from typing import List, Dict, Any
from retrieval.vector_store import PineconeVectorStore
from ingestion.embedder import get_embedding_model
from retrieval.hybrid_retriever import HybridRetriever

class Retriever:
    def __init__(self, mode="hybrid"):
        self.vector_store = PineconeVectorStore()
        self.hybrid = HybridRetriever(self.vector_store)
        self.mode = mode

    def retrieve(self, query, top_k=20, filters=None):
        if self.mode == "hybrid":
            return self.hybrid.retrieve(query,top_k)
        else:
            return self.vector_store.similarity_search(
                query=query,
                top_k=top_k,
                filters=filters
            )