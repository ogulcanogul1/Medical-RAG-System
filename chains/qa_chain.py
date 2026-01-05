from chains.rag_chain import RAGChain
from llm.base import BaseLLM 
from prompts.rag_prompt import build_rag_prompt

class QAChain:
    def __init__(self, rag_chain: RAGChain, llm: BaseLLM):
        self.rag_chain = rag_chain
        self.llm = llm

    def run(self, query: str) -> str:
        context = self.rag_chain.run(query)

        prompt = build_rag_prompt(
            context=context,
            question=query
        )
        print("DEBUG QAChain output:", repr(context))

        return self.llm.generate(prompt)