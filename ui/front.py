import gradio as gr 
import requests as r

def chat_fn(message, history):
    response = r.post(f'http://127.0.0.1:8001/chat/{message}')
    return response.json()

def file_upload(file):
    print(file)
    with open(file.name, 'rb') as f:
        response = r.post(f'http://127.0.0.1:8001/upload/', files={'file':f})
    print(response.json())
    return 'done'

with gr.Blocks() as demo:
    file = gr.File()
    btn = gr.Button('Upload')

    chat = gr.ChatInterface(
        fn=chat_fn,
    )

    output = gr.Textbox()

    btn.click(fn=file_upload, inputs=file, outputs=output)

demo.launch()