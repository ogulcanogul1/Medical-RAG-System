# typing modülünden List ve Dict tiplerini alıyoruz
# Bunlar sadece type hint içindir, çalışmayı etkilemez
from typing import List, Dict

# sentence-transformers kütüphanesinden CrossEncoder sınıfını alıyoruz
# CrossEncoder: query + dokümanı birlikte okuyup TEK skor üreten model
from sentence_transformers import CrossEncoder


class Reranker:
    def __init__(self, model_name: str = "BAAI/bge-reranker-base"):
        self.model = CrossEncoder(model_name)

    def rerank(
        self,
        query: str,
        documents: List[Dict],
        top_n: int = 5
    ) -> List[Dict]:

        clean_docs = [
            doc for doc in documents
            if doc.get("text") and len(doc["text"].strip()) > 60
        ]

        if not clean_docs:
            return []

        pairs = [(query, doc["text"]) for doc in clean_docs]

        scores = self.model.predict(pairs)

        for doc, score in zip(clean_docs, scores):
            doc["rerank_score"] = float(score)

        clean_docs.sort(key=lambda x: x["rerank_score"], reverse=True)

        return clean_docs[:top_n]



if __name__ == "__main__":
    pass