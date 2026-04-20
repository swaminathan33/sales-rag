from fastapi import FastAPI
from fastapi import UploadFile,File
from fastapi.responses import JSONResponse
from rag.main import Data_Uploader
from rag.main import Chat

du = Data_Uploader()
ch = Chat()
app = FastAPI()

@app.get('/')
def welcome():
    return 'Rag api is running'


@app.post('/upload/')
async def upload(file: UploadFile = File(...)):
    filename = file.filename
    filetype = file.content_type
    file_data = await file.read()

    with open(f'C:/Users/admin/Desktop/Newfolder/Python/Agentic-Ai/projects/sales-rag/api/files/{filename}', 'wb') as f :
        f.write(file_data)
    
    msg = du.upload(filename)
    
    return JSONResponse(content={'message':msg, 'filename':filename})

@app.post('/chat/{query}')
def chat(query:str):
    response = ch.chat(query)

    return response