from pathlib import Path

from langchain_core.documents import Document

from langchain_community.document_loaders import PyPDFLoader

from tqdm import tqdm

import re

DATA_DIR = Path("data")

def load_txt_documents():
    documents = []

    txt_files = list(DATA_DIR.glob("*.txt"))

    # print(txt_files)
    # print(type(txt_files))

    if(len(txt_files) <= 0) : 
        return []

    for file_path in tqdm(txt_files,desc="Text Dosyası okunuyor"):
        with open(file_path,"r",encoding="utf-8") as f:
            text = f.read()

        doc = Document(
            page_content=text,
            metadata={"source":file_path.name}
        )

        documents.append(doc)

    return documents


def clean_text(text):
    # 1. Uzun nokta dizilerini ve sonrasındaki sayfa numaralarını temizler
    # Örn: "Diyabet ................... 450" -> "Diyabet "
    # \.{2,} : En az 2 veya daha fazla yan yana noktayı yakalar
    # \s*\d* : Noktalardan sonra gelebilecek boşlukları ve sayfa numaralarını yakalar
    text = re.sub(r'\.{2,}\s*\d*', ' ', text)

    # 2. Birden fazla satır sonunu (\n) tek bir boşluğa indirger
    text = re.sub(r'\n+', ' ', text)

    # 3. Metin içinde kalan anlamsız kısa çizgi dizilerini veya özel karakterleri temizler
    # Özellikle PDF tablolarından kalan kalıntılar için
    text = re.sub(r'_{2,}', ' ', text)

    # 4. Birden fazla boşluğu (\s+) tek bir boşluk karakterine indirger
    text = re.sub(r'\s+', ' ', text)

    # 5. Başındaki ve sonundaki boşlukları temizle
    return text.strip()

def load_pdf_documents():
    documents = []

    pdf_files = list(DATA_DIR.glob("*.pdf"))

    #print(pdf_files)

    if(len(pdf_files) <= 0):
        return []
    # DATA_DIR içindeki tüm PDF'leri bul
    for file_path in tqdm(pdf_files,desc="Pdf Okunuyor"):
        # Her bir PDF için loader oluştur
        loader = PyPDFLoader(str(file_path))
        
        # load() fonksiyonu PDF'i sayfa sayfa böler ve metadata ekler
        pages = loader.load()
        
        # Her sayfaya dosya adını metadata olarak ekleyelim
        for page in pages:
            page.page_content = clean_text(page.page_content)
            page.metadata["source"] = file_path.name
            
        documents.extend(pages)
    
    return documents



def load_pdf_documents():
    PDF_CONFIG = {
    "merck_manual.pdf": {"start": 62, "end": 3740},
    "anatomy_physiology.pdf": {"start": 20, "end": -35},
    "default": {"start": 0, "end": None} # ayar yapılmamış dosyalar için
}
    documents = []
    pdf_files = list(DATA_DIR.glob("*.pdf"))

    for file_path in tqdm(pdf_files, desc="Pdf Okunuyor"):
        loader = PyPDFLoader(str(file_path))
        pages = loader.load()
        
        # Dosyaya özel ayarları çek, yoksa default'u kullan
        config = PDF_CONFIG.get(file_path.name, PDF_CONFIG["default"])
        start = config["start"]
        end = config["end"] 
        
        
        # Sayfaları dilimle
        active_pages = pages[start:end]
        
        for page in active_pages:
            page.page_content = clean_text(page.page_content)
            page.metadata["source"] = file_path.name
            # Hangi fiziksel sayfada olduğunu takip etmek için metadata ekle
            page.metadata["page_no"] = pages.index(page) + 1 
            
        documents.extend(active_pages)
    
    return documents


def fetch_documents():
    
    all_document = []

    txt_document = load_txt_documents()
    print("txt files loaded")

    pdf_document = load_pdf_documents()
    print("pdf files loaded")

    all_document.extend(txt_document)
    all_document.extend(pdf_document)

    return all_document

    