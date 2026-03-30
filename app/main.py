from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Load env
load_dotenv()

if not os.getenv("FIREWORKS_API_KEY"):
    raise ValueError("FIREWORKS_API_KEY is not set")

# Import router
from app.api import router

app = FastAPI(title="RAG Chatbot")

# Register routes
app.include_router(router)