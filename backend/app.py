
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai

app = FastAPI(title="MY OWN AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "name": "MY OWN AI",
        "status": "Backend is running"
    }

@app.post("/chat")
def chat(data: ChatRequest):
    message = data.message.strip()

    if not message:
        return {"reply": "Please type a message."}

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return {
            "reply": "Gemini API key is missing.",
            "ai_connected": False
        }

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=message
        )

        return {
            "reply": response.text or "No response received.",
            "ai_connected": True
        }

    except Exception:
        return {
            "reply": "Sorry, AI connection failed. Please try again.",
            "ai_connected": False
}
    
