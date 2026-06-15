from fastapi import FastAPI
from app.routers import chat, index

app = FastAPI(title="RAG Chatbot API")

app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(index.router, prefix="/index", tags=["index"])

@app.get("/health")
def check_health():
    return {"message": "ok"}
