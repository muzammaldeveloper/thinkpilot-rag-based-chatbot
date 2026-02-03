"""
Configuration settings for the RAG Chatbot
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # App Configuration
    APP_NAME = "Multi-Source RAG Chatbot"
    DEBUG = os.getenv("DEBUG", "False") == "True"
    
    # File Upload Settings
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'uploads')
    MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB
    ALLOWED_IMAGE_EXTENSIONS = {'jpeg', 'jpg', 'png', 'gif', 'tiff', 'bmp', 'pdf'}
    ALLOWED_DOCUMENT_EXTENSIONS = {'pdf', 'txt', 'doc', 'docx'}
    
    # ChromaDB Settings
    CHROMA_DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'chroma_db')
    COLLECTION_NAME = "rag_documents"
    
    # Embedding Model Settings
    EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"  # Fast and efficient
    # Alternative: "sentence-transformers/all-mpnet-base-v2" for better quality
    
    # Text Processing Settings
    CHUNK_SIZE = 500  # Number of characters per chunk
    CHUNK_OVERLAP = 50  # Overlapping characters between chunks
    
    # Retrieval Settings
    SIMILARITY_TOP_K = 5  # Number of similar documents to retrieve
    SIMILARITY_THRESHOLD = 0.5  # Minimum similarity score
    
    # LLM Settings (OpenAI compatible - CanopyWave)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "t6dZg1wSVUNsXubJZkM7ExThFun0-w8yti3cl7Hh8qo")
    OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://inference.canopywave.io/v1")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "moonshotai/kimi-k2-thinking")
    OPENAI_TEMPERATURE = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))
    OPENAI_MAX_TOKENS = int(os.getenv("OPENAI_MAX_TOKENS", "1000"))
    
    # System Prompt for LLM
    SYSTEM_PROMPT = """You are a helpful and knowledgeable AI assistant. 
    Use the provided context to answer the user's question accurately and concisely.
    If the context doesn't contain relevant information, politely say you don't have enough information to answer.
    Always be respectful, clear, and provide well-formatted responses.
    
    Context: {context}
    
    Question: {question}
    
    Answer:"""
    
    @classmethod
    def ensure_directories(cls):
        """Create necessary directories if they don't exist"""
        os.makedirs(cls.UPLOAD_FOLDER, exist_ok=True)
        os.makedirs(cls.CHROMA_DB_PATH, exist_ok=True)


# Initialize settings
settings = Settings()
settings.ensure_directories()
