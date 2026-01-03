from langchain_classic.embeddings import HuggingFaceEmbeddings

# "sentence-transformers/all-MiniLM-L6-v2"
# "text-embedding-3-small"
def get_embedding_model(model_name="sentence-transformers/all-MiniLM-L6-v2"):
    """
    Embedding modeli burada tanımlanır.
    Ingestion ve retrieval AYNI modeli kullanmalı.
    """
    return HuggingFaceEmbeddings(
        model_name=model_name
    )