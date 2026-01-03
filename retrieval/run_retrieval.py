from retrieval.retriever import Retriever
from retrieval.reranker import Reranker

query = "What is the difference between Deep Learning and Machine Learning?"


retriever = Retriever(mode="hybrid")


docs = retriever.retrieve(query, top_k=20)


docs_for_rerank = [
    {
        "text": doc.page_content,
        "source": doc.metadata.get("source"),
        "page": doc.metadata.get("page"),
        "metadata": doc.metadata,
    }
    for doc in docs
]


reranker = Reranker()
final_docs = reranker.rerank(query, docs_for_rerank)

for i, d in enumerate(final_docs, 1):
    print(f"[{i}] rerank_score={d['rerank_score']:.8f}")
    print(d["text"][:300])
    print("-" * 40)
