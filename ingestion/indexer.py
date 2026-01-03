from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone
from langchain_core.documents import Document

from ingestion.embedder import get_embedding_model


from config.settings import (
     PINECONE_API_KEY,
     PINECONE_INDEX_NAME
)


def build_vector_store(
    chunks: list[Document]
):
    
    #pc = Pinecone(api_key=PINECONE_API_KEY)

    # index = pc.Index(PINECONE_INDEX_NAME)

    embedding_model = get_embedding_model()

    vectorstore = PineconeVectorStore.from_documents(
        documents=chunks,
        embedding=embedding_model,
        index_name=PINECONE_INDEX_NAME
    )

    return vectorstore