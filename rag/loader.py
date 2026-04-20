from langchain_community.document_loaders import PyPDFLoader
from logs.logger import log

class Loader():
    def __init__(self):
        pass

    def pdfloader(self, path):
        try:
            loader = PyPDFLoader(file_path=path)
            docs = loader.load()
        except Exception as e:
            log(e)
            return e
        return docs
    