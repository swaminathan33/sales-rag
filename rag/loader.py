from langchain_community.document_loaders import PyPDFLoader

class Loader():
    def __init__(self):
        pass

    def pdfloader(self, path):
        loader = PyPDFLoader(file_path=path)
        docs = loader.load()
        return docs