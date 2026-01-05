from typing import List, Dict, Any
from retrieval.vector_store import PineconeVectorStore
from retrieval.hybrid_retriever import HybridRetriever

import re

class Retriever:
    def __init__(self, mode="hybrid", preprocess=True):
        self.vector_store = PineconeVectorStore()
        self.hybrid = HybridRetriever(self.vector_store)
        self.mode = mode
        self.preprocess = preprocess

    def retrieve(self, query, top_k=20, filters=None):
        if self.preprocess:
            query = self.preprocess_query(query)

        if self.mode == "hybrid":
            return self.hybrid.retrieve(query, top_k)
        else:
            return self.vector_store.similarity_search(
                query=query,
                top_k=top_k,
                filters=filters
            )
    
    def preprocess_query(self,query: str) -> str:
        # Fazla boşlukları temizle
        query = re.sub(r"\s+", " ", query).strip()

        # Sonda gereksiz noktalama varsa temizle
        query = re.sub(r"[?!.]+$", "", query)

        return query