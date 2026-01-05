from langchain_openai import ChatOpenAI
from llm.base import BaseLLM
from dotenv import load_dotenv

load_dotenv()

class OpenAILLM(BaseLLM):
    def __init__(
        self,
        model: str = "gpt-4o-mini",
        temperature: float = 0.2,
    ):
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature,
        )

    def generate(self, prompt: str) -> str:
        response = self.llm.invoke(prompt)

        
        return response.content
    
if __name__ == "__main__":
    llm = OpenAILLM()
    print("xyz")
    text = llm.generate("What is the difference between fine tuning and rag?")
    print(text)