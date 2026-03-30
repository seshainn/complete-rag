import gradio as gr
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL")

def format_chunks(chunks):
    if isinstance(chunks, list):
        chunks = " ".join(chunks)

    return chunks.replace("\n", " ").replace("\r", ". ")

def upload_file(file):
    files = {
        "file": (file.name, open(file.name, "rb"))
    }
    res = requests.post(f"{API_URL}/upload", files=files)
    return res.json()["message"]
    # data = res.json()
    # print("RESPONSE:", data)
    # return data

def ask_question(question):
    # Step 1: get chunks
    res = requests.get(f"{API_URL}/query", params={"q": question})
    chunks = res.json()["chunks"]

    # Step 2: stream response
    response = requests.get(
        f"{API_URL}/stream",
        params={"q": question},
        stream=True
    )

    partial = ""

    #yield format_chunks(chunks), f"**You:** {question}", ""

    for line in response.iter_lines():
        if line:
            text = line.decode("utf-8")
            partial += text
            if "i don't know" in partial.lower():
                chunks = []
            yield (
                gr.update(value=format_chunks(chunks), visible=True),
                f"**You:** {question}", 
                partial
            ) # return chunks and partial response

css = """

body {
    background-color: #e5e7eb;
}

.main-container {
    max-width: 50%;
    margin: 40px auto;   /* center horizontally + top spacing */
    background: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.1);
}

.blue-btn {
    background-color: #3b82f6;
    color: white;
}
.blue-btn:hover {
    background-color: #93c5fd;
}
.app-header {
    text-align: center;
    font-size: 32px;
    font-weight: 800;
    background: linear-gradient(90deg, #3b82f6, #60a5fa, #3b82f6);
    background-size: 200% auto;
    color: transparent;
    background-clip: text;
    -webkit-background-clip: text;
    animation: shine 3s linear infinite;
    margin-bottom: 20px;
}

/* Animation */
@keyframes shine {
    to {
        background-position: 200% center;
    }
}
"""

with gr.Blocks(css=css) as demo:
    with gr.Column(elem_classes="main-container"):
        gr.Markdown("## 🤖 RAG Chatbot App", elem_classes="app-header")
        file = gr.File()
        upload_btn = gr.Button("Upload", elem_classes="blue-btn")
        status = gr.Markdown()

        question = gr.Textbox(
            label=None,
            placeholder="Type your question here ..."
        )
        ask_btn = gr.Button("Ask", elem_classes="blue-btn")

        retrieved = gr.Textbox(label="Retrieved Chunks", visible=False)
        user_question_display = gr.Markdown()
        answer = gr.Markdown()

        upload_btn.click(upload_file, inputs=file, outputs=status)
        ask_btn.click(ask_question, inputs=question, outputs=[retrieved, user_question_display, answer]).then(lambda: "", None, question)

demo.launch()