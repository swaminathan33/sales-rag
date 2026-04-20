from langchain_text_splitters import RecursiveCharacterTextSplitter
from logs.logger import log
class Chunking():
    def __init__(self):
        pass 

    def chunker(self, docs):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=100,
            chunk_overlap=50
        )
        try:
            chunks = splitter.split_documents(docs)
        except Exception as e:
            log(e)

        return chunks
    