from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import chat, index

app = FastAPI(title="RAG Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(index.router, prefix="/index", tags=["index"])

@app.get("/health")
def check_health():
    return {"message": "ok"}
