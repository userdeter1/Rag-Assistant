import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env.local")

class Settings:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    INDEX_CHUNK_SIZE = int(os.getenv("INDEX_CHUNK_SIZE", "500"))
    INDEX_CHUNK_OVERLAP = int(os.getenv("INDEX_CHUNK_OVERLAP", "50"))
    CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma_db")
    CHROMA_COLLECTION = os.getenv("CHROMA_COLLECTION", "documents")
    CHAT_RETRIEVAL_TOP_K = int(os.getenv("CHAT_RETRIEVAL_TOP_K", "4"))

settings = Settings()
