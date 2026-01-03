from retrieval.keyword_retriever import KeywordRetriever

class HybridRetriever:
    def __init__(self, vector_store,total_chunks:int | None = None):
        self.vector_store = vector_store
        self.total_chunks = total_chunks

    def retrieve(self, query: str,top_k:int):
        dense_docs = self.vector_store.similarity_search_documents(
            query=query,
            top_k=top_k
        )

        keyword_retriever = KeywordRetriever(dense_docs)
        keyword_docs = keyword_retriever.retrieve(query)

        seen = set()
        final_docs = []

        for doc in keyword_docs + dense_docs:
            key = (
                doc.metadata.get("source"),
                doc.metadata.get("page"),
                doc.page_content[:80]
                ) #random key
            
            if key not in seen:
                seen.add(key)
                final_docs.append(doc)

        if self.total_chunks is None:
            return final_docs
        else:
            return final_docs[:self.total_chunks]

