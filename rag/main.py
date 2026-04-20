from .loader import Loader
from .chunking import Chunking
from .database import Database
from .embedding import Embedding
from .llm import LLM
from langchain_chroma import Chroma

ld = Loader()
ch = Chunking()
db = Database()
eb = Embedding()
llm = LLM()



# retrieve it 

class Data_Uploader():
    def __init__(self):
        pass

    def upload(self, filename):
        # load document
        docs = ld.pdfloader(f'C:/Users/admin/Desktop/Newfolder/Python/Agentic-Ai/projects/sales-rag/api/files/{filename}')
        # create chunks 
        chunks =  ch.chunker(docs)
        # embedding fn 
        embedder = eb.embedder()
        # store in db
        retriever = db.inject_db(chunks, embedder)

        return 'Successfully uploaded'

class Chat():
    def __init__(self):
        pass

    def chat(self, query):
        client = Chroma(collection_name='rag-testing', embedding_function=eb.embedder())
        retriever = client.as_retriever(
            search_kwargs={'k':2}
        )
        context = retriever.invoke(query)
        # prompt it 
        prompt = f""" 
            you are a helpful assistant, based on the context provided below
            answer user question 

            context - {context}

            question - {query}

        """
        # send it back 
        l = llm.llm_generate()
        response = l.invoke(prompt)
        return response.content