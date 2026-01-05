from fastapi import APIRouter, Depends
from api.schemas import AskRequest, AskResponse
from api.dependencies import get_qa_chain
from chains.qa_chain import QAChain


"""
APIRouter:
- FastAPI'de endpoint'leri modüler şekilde tanımlamak için kullanılır
- Bu router daha sonra main.py içinde app'e eklenir
"""
router = APIRouter()


"""
POST /ask endpoint'i

- Kullanıcı bu endpoint'e bir soru gönderir
- response_model=AskResponse:
    * Dönen verinin AskResponse şemasına uymasını zorunlu kılar
    * Swagger'da otomatik dokümantasyon üretir
"""
"""
    request: AskRequest
    - Kullanıcının gönderdiği JSON body
    - İçinde 'question' alanı bulunur
    - FastAPI bu veriyi otomatik olarak AskRequest objesine çevirir
"""
"""
    qa_chain: QAChain
    - Depends(get_qa_chain) sayesinde FastAPI bu objeyi otomatik sağlar
    - get_qa_chain() fonksiyonu çağrılır
    - @lru_cache olduğu için QAChain sadece BİR KEZ oluşturulur
    - Her request'te aynı QAChain instance kullanılır
"""
@router.post("/ask", response_model=AskResponse)
def ask(
    request: AskRequest,
    qa_chain: QAChain = Depends(get_qa_chain),
):
    """
    QAChain.run():
    - Kullanıcının sorusunu alır
    - RAGChain ile context üretir
    - Prompt'u oluşturur
    - LLM'i çağırır
    - Nihai cevabı string olarak döner
    """
    answer = qa_chain.run(request.question)

    """
    AskResponse:
    - API'nin kullanıcıya döneceği response objesi
    - answer: LLM tarafından üretilen cevap
    - sources: Şimdilik None
        * İleride bu alana kullanılan chunk'lar eklenecek
    """
    return AskResponse(
        answer=answer,
        sources=None
    )
