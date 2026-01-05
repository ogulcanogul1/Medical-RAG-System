from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
def chunk_documents(
        documents:list[Document],
        chunk_size:int = 1200,
        chunk_overlap:int = 200):
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap
    )

    chunks = splitter.split_documents(documents=documents)

    return chunks