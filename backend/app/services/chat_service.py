from fastapi import HTTPException
import chromadb
from app.core.config import settings
from agno.knowledge.embedder.openai_like import OpenAILikeEmbedder
from agno.agent import Agent
from agno.models.groq import Groq

class ChatService:
    @staticmethod
    def chat(message: str) -> str:
        try:
            # 1. EMBED QUERY
            print("Step 1/4: Embedding query...")
            embedder = OpenAILikeEmbedder(
                api_key=settings.GROQ_API_KEY,
                base_url="https://api.groq.com/openai/v1",
                id="qwen3-embedding"
            )
            embedding = embedder.get_embedding(message)
            if not embedding:
                raise HTTPException(status_code=500, detail="Failed to generate embedding for the query.")

            # 2. RETRIEVE
            print("Step 2/4: Retrieving chunks...")
            chroma_client = chromadb.PersistentClient(path=settings.CHROMA_PATH)
            collection = chroma_client.get_or_create_collection(name=settings.CHROMA_COLLECTION)
            
            results = collection.query(
                query_embeddings=[embedding],
                n_results=settings.CHAT_RETRIEVAL_TOP_K
            )
            
            # Check if any documents were returned
            if not results["documents"] or not results["documents"][0]:
                return "No relevant documents were found in the knowledge base."
                
            chunks = results["documents"][0]

            # 3. BUILD CONTEXT
            print("Step 3/4: Building context...")
            context = "Context:\n" + "\n\n".join(chunks)

            # 4. GENERATE
            print("Step 4/4: Generating response...")
            agent = Agent(
                model=Groq(id="llama-3.3-70b-versatile", api_key=settings.GROQ_API_KEY),
                description=(
                    "You are a professional, precise, and helpful AI assistant. "
                    "Your task is to answer the user's question based STRICTLY on the provided context documents.\n\n"
                    "Follow these rules meticulously:\n"
                    "1. Rely ONLY on the information present in the context. Do not use external knowledge, hallucinate, or guess.\n"
                    "2. If the answer cannot be deduced from the context, you must reply exactly with: \"I'm sorry, but I don't have enough information in the provided documents to answer that question.\"\n"
                    "3. Be concise, clear, and use markdown formatting (e.g., bullet points, bold text) to structure your response for readability.\n"
                    "4. Do not refer to the context directly in your final response (e.g., avoid phrases like 'According to the text...' or 'The context says...'). Just provide the answer."
                ),
                show_tool_calls=False,
                markdown=True
            )
            
            prompt = f"{context}\n\nUser Question: {message}"
            response = agent.run(prompt)
            
            # Extract content string from RunResponse
            return response.content

        except Exception as e:
            print(f"Error in chat pipeline: {e}")
            raise HTTPException(status_code=500, detail=str(e))