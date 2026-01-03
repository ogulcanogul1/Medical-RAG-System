from pathlib import Path

from langchain_core.documents import Document



DATA_DIR = Path("data")

def load_documents():
    documents = []

    for file_path in DATA_DIR.glob("*.txt"):
        with open(file_path,"r",encoding="utf-8") as f:
            text = f.read()

        doc = Document(
            page_content=text,
            metadata={"source":file_path.name}
        )

        documents.append(doc)

    return documents