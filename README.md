# Klinik Odaklı RAG (Retrieval-Augmented Generation) Sistemi

Bu proje, **klinik ve tıbbi metinler** üzerinde çalışan, **güvenilir kaynaklara dayalı** ve **açıklanabilir** cevaplar üretmeyi amaçlayan bir **Retrieval-Augmented Generation (RAG)** sistemidir.

Sistem; klinik kılavuzlar, tıbbi el kitapları ve derleme makaleler gibi **otoriter metinleri** kullanarak, büyük dil modellerinin (LLM) daha **kontrollü, gerekçeli ve klinik dile uygun** yanıtlar üretmesini sağlar.

---

## Projenin Amacı

Bu projenin temel hedefleri:

- Klinik dil ve terminolojiye uygun cevaplar üretmek  
- “Model sallıyor mu?” problemini azaltmak  
- Yanıtları **geri getirilen gerçek metinlere** dayandırmak  
- Hibrit arama (keyword + semantic) ile daha güçlü retrieval sağlamak  
- Modüler ve genişletilebilir bir RAG mimarisi kurmak  

---

## Genel Sistem Mimarisi

Aşağıdaki diyagram, sistemin uçtan uca genel mimarisini göstermektedir.  
Dokümanların alınmasından başlayarak, klinik cevap üretimine kadar olan tüm süreci özetler.

![Genel Sistem Mimarisi](assets/images/ProjectDiagram.jpg)

---

## Doküman Alma ve İndeksleme (Ingestion Pipeline)

Bu aşamada sistem, ham klinik dokümanları alır ve aramaya hazır hale getirir.

Kullanılan doküman türleri:
- PDF (klinik kılavuzlar, el kitapları)
- TXT (düz metin kaynaklar)

![Doküman İndeksleme Pipeline](assets/images/Ingestion.jpg)

### Bu aşamada yapılan işlemler:
- PDF ve TXT dosyalarının yüklenmesi  
- Metin temizleme (regex tabanlı cleanup)  
- PDF sayfa filtreleme (konfigürasyon ile)  
- Kaynak ve sayfa numarası gibi metadata ekleme  
- Dokümanların parçalara ayrılması (chunking)  
- Embedding oluşturma  
- Vektör veritabanına indeksleme  


---

## Sorgu İşleme ve Yanıt Üretimi (Retrieval & Generation Flow)

Aşağıdaki diyagram, kullanıcının sorduğu bir sorunun sistem içinde nasıl işlendiğini göstermektedir.

![Retrieval ve Generation Akışı](assets/images/Retrieval_Generation_Flow.jpg)

### Retrieval stratejisi:
- **Keyword Retrieval:** Tıbbi terimler için kelime bazlı arama  
- **Semantic Search:** Vektör tabanlı anlamsal arama  
- **Hybrid Merge:** Keyword ve semantic sonuçların birleştirilmesi  
- **Reranker (opsiyonel):** En alakalı sonuçların öne çıkarılması  

### Generation aşaması:
- En alakalı metin parçaları birleştirilir  
- Sistem ve RAG prompt’ları oluşturulur  
- LLM çağrısı yapılır  
- Klinik dile uygun, gerekçeli bir yanıt üretilir  

---

## Sorgu Ön İşleme (Query Preprocessing)

Sorgular, retrieval aşamasından önce **hafif bir ön işleme** tabi tutulur.

Bu aşamada:
- Fazla boşluklar temizlenir  
- Sondaki gereksiz noktalama işaretleri kaldırılır  

Bilinçli olarak **lowercase uygulanmamaktadır**.  
Bunun sebebi, klinik kısaltmaların (ICU, COPD, ARDS vb.) bozulmasını önlemektir.

---

## Tasarım Yaklaşımı

Bu sistem tasarlanırken aşağıdaki prensipler gözetilmiştir:

- **Klinik dil önceliklidir**  
- Yanıtlar mutlaka geri getirilen metinlere dayanır  
- Her aşama modülerdir ve bağımsız geliştirilebilir  
- Retrieval ve generation açıkça ayrılmıştır  
- Diyagramlar ile mimari net biçimde ifade edilmiştir  

---

## Geliştirmeye Açık Alanlar

- Alan özel reranker modelleri  
- Retrieval değerlendirme metrikleri (Recall@K, MRR)  
- Kaynak bazlı atıf formatları  
- Multimodal genişleme (görüntü + yapılandırılmış veri)  

---

## Uyarı

Bu proje **araştırma ve eğitim amaçlıdır**.  
Üretilen çıktılar **tıbbi teşhis veya tedavi önerisi** olarak kullanılmamalıdır.

## Proje Durumu

Bu proje **aktif olarak geliştirilmektedir**.

Mevcut sürüm, klinik odaklı bir RAG mimarisinin temel yapı taşlarını ve uçtan uca akışını göstermeyi amaçlamaktadır. Sistem mimarisi, ingestion pipeline ve retrieval–generation süreçleri bilinçli olarak bu aşamada sunulmuştur.

Gelecek çalışmalarda performans iyileştirmeleri, ek değerlendirme metrikleri ve alan-özel geliştirmeler planlanmaktadır.