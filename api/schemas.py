from pydantic import BaseModel
from typing import Optional, List


from pydantic import BaseModel
from typing import Optional, List


class AskRequest(BaseModel):
    """
    API'ye gelen isteğin (request) gövdesini tanımlar
    Kullanıcıdan sadece bir soru (question) bekliyoruz
    Örnek JSON:
    {
      "question": "What is machine learning?"
    }
    """
    question: str


class SourceChunk(BaseModel):
    # Bir cevabın hangi doküman parçalarına (chunk) dayandığını göstermek için kullanılır

    # Chunk'ın geldiği dosya veya kaynak adı
    # Örn: "lecture_notes.pdf", "sample.txt"
    # Optional çünkü bazen kaynak bilgisi olmayabilir
    source: Optional[str]

    # Chunk'ın sayfa numarası (PDF gibi dokümanlar için)
    # Optional çünkü her veri sayfa kavramına sahip olmayabilir
    page: Optional[int]

    # Asıl kullanılan metin parçası (chunk içeriği)
    # RAG sistemi bu metni kullanarak cevabı üretir
    text: str


class AskResponse(BaseModel):
    """
    API'nin kullanıcıya döneceği cevabın yapısını tanımlar

    LLM tarafından üretilmiş nihai cevap
    answer: str

    Cevabın dayandığı kaynaklar (chunk listesi)
    Optional çünkü:
    - ilk aşamada kaynak döndürmeyebiliriz
    - veya kullanıcı sadece cevabı isteyebilir
    
    Örnek:
    [
      {
        "source": "sample.txt",
        "page": 2,
        "text": "Machine learning is a subfield of AI..."
      }
    ]
    """
    answer: str
    sources: Optional[List[SourceChunk]] = None
