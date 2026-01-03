from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document
from typing import List


class KeywordRetriever:
    """
    BM25 tabanlı keyword retriever.
    Dense retrieval'dan gelen Document listesi üzerinde çalışır.
    """

    def __init__(self, documents: List[Document], k: int = 5):
        
        self.retriever = BM25Retriever.from_documents(documents)
        self.retriever.k = k

    def retrieve(self, query: str) -> List[Document]:
        return self.retriever.invoke(query)