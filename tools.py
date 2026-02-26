# tools.py

from langchain_community.document_loaders import PyPDFLoader

class FinancialDocumentTool:

    @staticmethod
    def read_data_tool(path: str):
        loader = PyPDFLoader(path)
        docs = loader.load()

        full_report = ""
        for doc in docs:
            full_report += doc.page_content + "\n"

        return full_report