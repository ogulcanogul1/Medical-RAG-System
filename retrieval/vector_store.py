from typing import List, Dict, Any

from ingestion.embedder import get_embedding_model
from langchain_pinecone import PineconeVectorStore as PineconeVS

from config import settings

class PineconeVectorStore:

    def __init__(self):
    
        self.embeddings = get_embedding_model()

     
        self.vectorstore = PineconeVS.from_existing_index(
            index_name=settings.PINECONE_INDEX_NAME,
            embedding=self.embeddings,
        )

    def similarity_search(
        self,
        query: str,               
        top_k: int = 5,
        filters: Dict[str, Any] | None = None,
    ) -> List[Dict[str, Any]]:
        """
        Query text'e göre en alakalı dokümanları getirir.

        LangChain burada:
        - query → embedding
        - Pinecone search
        - sonucu Document objelerine çevirir
        """

        
        documents = self.vectorstore.similarity_search(
            query=query,
            k=top_k,
            filter=filters
        )

        
        results = []
        for doc in documents:
            results.append({
                
                "text": doc.page_content,
                # Ingestion sırasında metadata'ya koyulan bilgiler
                "source": doc.metadata.get("source"),
                "page": doc.metadata.get("page"),
                "metadata": doc.metadata,
            })

        return results
    
    def similarity_search_documents(self, query: str, top_k: int = 10):
        chunks = self.vectorstore.similarity_search(query=query, k=top_k)
        return chunks