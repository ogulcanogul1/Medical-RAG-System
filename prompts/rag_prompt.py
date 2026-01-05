

from pathlib import Path

SYSTEM_PROMPT_PATH = Path(__file__).parent / "system_prompt.txt"


def load_system_prompt() -> str:
    return SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")

def build_rag_prompt(context: str, question: str) -> str:
    system_prompt = load_system_prompt()

    return f"""{system_prompt}

Context:
{context}

Question:
{question}

Answer:
"""

if __name__=="__main__":
    #print(SYSTEM_PROMPT_PATH)
    print(build_rag_prompt("example context","example question"))
