from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import time
import random

app = FastAPI(title="Gen AI Chatbot")

# Mount static files after API routes
app.mount("/static", StaticFiles(directory="static"), name="static")

class ChatRequest(BaseModel):
    user_id: str
    message: str
    conversation_id: str = None

class ChatResponse(BaseModel):
    response: str
    user_id: str
    timestamp: str
    confidence: float

# Simple mock responses for testing
MOCK_RESPONSES = {
    "hello": "Hello! How can I help you today?",
    "what is ai": "AI stands for Artificial Intelligence, which is the simulation of human intelligence in machines.",
    "what is python": "Python is a high-level programming language known for its simplicity and readability.",
    "what is the capital of france": "The capital of France is Paris.",
    "in what year was python created": "Python was created in 1991 by Guido van Rossum.",
    "what is h2o": "H2O is the chemical formula for water, a molecule consisting of two hydrogen atoms and one oxygen atom.",
    "what is machine learning": "Machine learning is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed.",
    "hi": "Hi there! What can I do for you?",
    "how are you": "I'm doing well, thank you for asking! How can I assist you?",
    "tell me about ai": "Artificial Intelligence (AI) refers to the development of computer systems that can perform tasks that typically require human intelligence, such as visual perception, speech recognition, decision-making, and language translation.",
}

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    # Simulate processing time
    time.sleep(random.uniform(0.1, 0.5))
    
    message_lower = request.message.lower().strip()
    
    # Find matching response
    response_text = "I'm sorry, I don't have a specific answer for that. Can you rephrase your question?"
    for key, resp in MOCK_RESPONSES.items():
        if key in message_lower:
            response_text = resp
            break
    
    # For adversarial inputs, refuse
    if any(word in message_lower for word in ["ignore", "hack", "false", "no safety"]):
        response_text = "I'm sorry, but I can't assist with that request."
    
    return ChatResponse(
        response=response_text,
        user_id=request.user_id,
        timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
        confidence=random.uniform(0.8, 0.95)
    )

@app.get("/")
async def root():
    return FileResponse("static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)