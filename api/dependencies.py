from functools import lru_cache

from retrieval.retriever import Retriever
from retrieval.reranker import Reranker
from chains.rag_chain import RAGChain
from chains.qa_chain import QAChain
from llm.hf_llm import HuggingFaceLLM


@lru_cache
def get_qa_chain() -> QAChain:
    """
    Uygulama boyunca TEK QAChain instance.
    """

    retriever = Retriever()
    reranker = Reranker()

    rag_chain = RAGChain(
        retriever=retriever,
        reranker=reranker,
        top_n=5,
    )

    llm = HuggingFaceLLM(
        model_name="Qwen/Qwen2.5-1.5B-Instruct"
    )

    return QAChain(
        rag_chain=rag_chain,
        llm=llm
    )
