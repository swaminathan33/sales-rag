from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv
import os 

load_dotenv()
API = os.getenv('OPENROUTER_API_KEY')


class LLM():
    def __init__(self):
        pass

    def llm_generate(self):
        llm = ChatOpenRouter(
            model='openai/gpt-4o-mini',
            api_key=API
        )

        return llm