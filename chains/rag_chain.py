from retrieval.retriever import Retriever
from retrieval.reranker import Reranker


class RAGChain:
    def __init__(
        self,
        retriever: Retriever,
        reranker: Reranker,
        top_n: int = 5,
        max_context_chars: int = 3000,
    ):
        self.retriever = retriever
        self.reranker = reranker
        self.top_n = top_n
        self.max_context_chars = max_context_chars

    def _build_context(self, docs):
        context_parts = []
        total_len = 0

        for d in docs:
            text = d["text"].strip()
            if not text:
                continue

            if total_len + len(text) > self.max_context_chars:
                break

            context_parts.append(text)
            total_len += len(text)

        return "\n\n".join(context_parts)

    def run(self, query: str) -> str:
        docs = self.retriever.retrieve(query)

        # Document → dict (reranker için)
        docs_for_rerank = [
            {
                "text": d.page_content,
                "source": d.metadata.get("source"),
                "page": d.metadata.get("page"),
                "metadata": d.metadata,
            }
            for d in docs
        ]

        reranked_docs = self.reranker.rerank(
            query=query,
            documents=docs_for_rerank,
            top_n=self.top_n
        )

        return self._build_context(reranked_docs)