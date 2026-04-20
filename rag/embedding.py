from langchain_community.embeddings import HuggingFaceEmbeddings

class Embedding():
    def __init__(self):
        pass 

    def embedder(self):
        hfe = HuggingFaceEmbeddings(
            model_name='sentence-transformers/all-MiniLM-L6-v2'
        )
        return hfe
        