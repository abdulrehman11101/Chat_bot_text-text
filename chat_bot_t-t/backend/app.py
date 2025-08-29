import os
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests

# Import your local modules
from .database import Base, engine, get_db
from .models import Message
from .schemas import ChatRequest, ChatResponse, ChatTurn
from fastapi.staticfiles import StaticFiles

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY is not set! Pass it via -e GROQ_API_KEY=...")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
CORS_ORIGINS = [o.strip() for o in os.getenv("CORS_ORIGINS", "*").split(",")]

app = FastAPI(title="Chatbot TT (Groq)")
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS if CORS_ORIGINS != ["*"] else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

@app.post("/api/chat", response_model=ChatResponse)
def chat(req: ChatRequest, db: Session = Depends(get_db)):
    # Save user message
    user_message = Message(role="user", content=req.message)
    db.add(user_message)
    db.commit()
    db.refresh(user_message)

    # Prepare message history for the API call
    messages = []
    if req.history:
        for msg in req.history:
            messages.append({"role": msg.role, "content": msg.content})
    messages.append({"role": "user", "content": req.message})

    # Call Groq API
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    payload = {
        "model": GROQ_MODEL,
        "messages": messages,
        "temperature": 0.7,
        "stream": False
    }
    
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=60)
        r.raise_for_status()
        data = r.json()
        reply = data["choices"][0]["message"]["content"]

        # Save assistant message
        assistant_message = Message(role="assistant", content=reply)
        db.add(assistant_message)
        db.commit()
        db.refresh(assistant_message)

        return {"reply": reply}
    except requests.exceptions.RequestException as e:
        # Handle API errors gracefully
        error_message = f"Error calling Groq API: {str(e)}"
        # Save error message as assistant response for context
        error_response = Message(role="assistant", content=error_message)
        db.add(error_response)
        db.commit()
        raise HTTPException(status_code=500, detail="Failed to get response from AI service")

# Optionally serve a health endpoint
@app.get("/health")
def health():
    return {"ok": True}

# # (Optional) mount a static dir if needed
# app.mount("/static", StaticFiles(directory="static"), name="static")