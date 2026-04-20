from langchain_text_splitters import RecursiveCharacterTextSplitter

class Chunking():
    def __init__(self):
        pass 

    def chunker(self, docs):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=100,
            chunk_overlap=50
        )

        chunks = splitter.split_documents(docs)

        return chunks
    