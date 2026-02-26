from langchain.document_loaders import PyPDFLoader

def extract_pdf_text(path: str) -> str:
    loader = PyPDFLoader(path)
    docs = loader.load()

    full_text = ""
    for doc in docs:
        full_text += doc.page_content + "\n"

    return full_text