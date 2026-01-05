from ingestion.chunker import chunk_documents
from ingestion.indexer import build_vector_store
from ingestion.loader import fetch_documents

def run():
    # 1) Veriyi yükle
    documents = fetch_documents()
    
    print(f"{len(documents) if len(documents) else 0} doküman yüklendi")

    # 2) Chunk’la
    chunks = chunk_documents(documents)
    print(f"{len(chunks) if len(chunks) else 0} chunk üretildi")

    # 3) Vector DB oluştur
    build_vector_store(chunks)
    print("Vector DB başarıyla oluşturuldu")


if __name__ == "__main__":
    run()

# uvicorn api.main:app --reload 