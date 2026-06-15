import io
from fastapi import UploadFile, HTTPException
from PyPDF2 import PdfReader
from app.core.config import settings

from agno.knowledge.chunking.recursive import RecursiveChunking
from agno.knowledge.embedder.openai_like import OpenAILikeEmbedder
from agno.knowledge.document import Document
import chromadb

class IndexService:
    @staticmethod
    def process_pdf(file: UploadFile) -> int:
        try:
            # 1. UPLOAD
            print("Step 1/4: Uploading...")
            file_bytes = file.file.read()
            pdf_reader = PdfReader(io.BytesIO(file_bytes))
            text = ""
            for page in pdf_reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
            
            if not text.strip():
                raise HTTPException(status_code=400, detail="Could not extract text from the PDF.")

            # 2. CHUNK
            print("Step 2/4: Chunking...")
            chunker = RecursiveChunking(
                chunk_size=settings.INDEX_CHUNK_SIZE,
                overlap=settings.INDEX_CHUNK_OVERLAP
            )
            # Agno's chunker expects a Document, or a list of Documents usually, but we can check its interface.
            # Usually chunking strategies have a chunk() method or similar, but the prompt says "Split the PDF text into chunks"
            # We wrap the text in a Document first, because Agno chunkers typically process Document objects.
            doc = Document(content=text, id=file.filename)
            chunks = chunker.chunk(doc)

            # 3. EMBED
            print("Step 3/4: Embedding...")
            embedder = OpenAILikeEmbedder(
                api_key=settings.GROQ_API_KEY,
                base_url="https://api.groq.com/openai/v1",
                id="qwen3-embedding"
            )
            
            # Extract texts from chunks and get embeddings
            # We assume chunk is an object with a 'text' property or it is a string.
            # For Agno Document chunks, they usually have 'content' or 'text'.
            # Let's map it safely.
            chunk_texts = [c.content if hasattr(c, "content") else c.text for c in chunks]
            
            embeddings = []
            for t in chunk_texts:
                embedding = embedder.get_embedding(t)
                if not embedding:
                    raise HTTPException(status_code=400, detail="Failed to generate embedding (check API key or model availability).")
                embeddings.append(embedding)

            # 4. STORE
            print("Step 4/4: Storing...")
            chroma_client = chromadb.PersistentClient(path=settings.CHROMA_PATH)
            collection = chroma_client.get_or_create_collection(name=settings.CHROMA_COLLECTION)
            
            # Generate IDs for each chunk
            ids = [f"{file.filename}-chunk-{i}" for i in range(len(chunks))]
            
            collection.add(
                documents=chunk_texts,
                embeddings=embeddings,
                ids=ids,
                metadatas=[{"source": file.filename}] * len(chunks)
            )
            
            return len(chunks)

        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
