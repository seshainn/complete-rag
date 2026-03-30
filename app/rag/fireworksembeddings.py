from langchain_core.embeddings import Embeddings
import requests
import os

class FireworksEmbeddings(Embeddings):
    def __init__(self):
        self.api_key = os.getenv("FIREWORKS_API_KEY")
        self.url = "https://api.fireworks.ai/inference/v1/embeddings"
        self.model = "fireworks/qwen3-embedding-8b"

    def embed_documents(self, texts):
        response = requests.post(
            self.url,
            json={"input": texts, "model": self.model},
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
        )
        data = response.json()
        return [item["embedding"] for item in data["data"]]

    def embed_query(self, text):
        return self.embed_documents([text])[0]