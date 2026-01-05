from langchain_huggingface import HuggingFacePipeline
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from llm.base import BaseLLM
import torch
from dotenv import load_dotenv

load_dotenv()

# "mistralai/Mistral-7B-Instruct-v0.2"
class HuggingFaceLLM(BaseLLM):
    def __init__(
        self,
        model_name: str = "Qwen/Qwen2.5-1.5B-Instruct",
        max_new_tokens: int = 512,
        temperature: float = 0.2,
        device: str | None = None,
    ):
        if device is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"

        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16 if device == "cuda" else torch.float32,
            device_map="auto" if device == "cuda" else None,
        )

        hf_pipeline = pipeline(
            "text-generation",
            model=model,
            tokenizer=tokenizer,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            do_sample=True,
        )

        self.llm = HuggingFacePipeline(pipeline=hf_pipeline)

    def generate(self, prompt: str) -> str:
        response = self.llm.invoke(prompt)

        #print("\nMy RESPONSE : " + response)

        if "Answer:" in response:
            print("******************* Answer içeriyor *******************")
            text = response.split("Answer:", 1)[-1].strip()
            print(text)
            return text

        # LangChain farklı tipler döndürebilir; hepsini string'e indir
        # if isinstance(response, str):
        #     return response

        # if hasattr(response, "content"):
        #     return response.content

        return response.strip()
        

if __name__ == "__main__":

    llm = HuggingFaceLLM()

    text = llm.generate("What is Deep Learning")

    print(text)