from langchain_chroma import Chroma

class Database():
    def __init__(self):
        pass
    
    def inject_db(self, chunks, embedding_function):
        client = Chroma.from_documents(
            documents=chunks,
            embedding=embedding_function,
            collection_name='rag-testing'
        )

        

        retriever = client.as_retriever(
            search_kwargs={'k':2}
        )


        return retriever