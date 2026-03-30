#from langchain_openai import OpenAIEmbeddings
#import os
from langchain_community.embeddings import OllamaEmbeddings
import requests
import os

FIREWORKS_API_KEY = os.getenv("FIREWORKS_API_KEY")

def get_embeddings(texts):
    url = "https://api.fireworks.ai/inference/v1/embeddings"

    payload = {
        "input": texts,  # 🔥 pass list of texts
        "model": "fireworks/qwen3-embedding-8b",
    }

    headers = {
        "Authorization": f"Bearer {FIREWORKS_API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)
    data = response.json()

    # Extract embeddings
    return [item["embedding"] for item in data["data"]]

def get_embedding_model():
    # embeddings = OpenAIEmbeddings(
    #     model="nomic-ai/nomic-embed-text-v1.5",  # Fireworks embedding model
    #     base_url="https://api.fireworks.ai/inference/v1",
    #     api_key=os.getenv("FIREWORKS_API_KEY")
    # )
    # return embeddings
    ####################### OLLAMA ###############################
    return OllamaEmbeddings(
        model="nomic-embed-text"  # local embedding model
    )