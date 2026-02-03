"""
Embedding Model - Convert text to vector embeddings using sentence-transformers
"""
from typing import List, Optional
from langchain_huggingface import HuggingFaceEmbeddings
from src.config.settings import settings
import os


class EmbeddingModel:
    """Service to generate embeddings using sentence-transformers"""
    
    _instance = None
    _embeddings = None
    
    def __new__(cls):
        """Singleton pattern to ensure only one instance"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self, model_name: str = None):
        """
        Initialize embedding model with lazy loading
        
        Args:
            model_name (str): Name of the sentence-transformers model
        """
        if not hasattr(self, 'initialized'):
            self.model_name = model_name or settings.EMBEDDING_MODEL_NAME
            self.initialized = True
    
    @property
    def embeddings(self) -> HuggingFaceEmbeddings:
        """
        Lazy load embeddings model only when needed
        
        Returns:
            HuggingFaceEmbeddings: Embeddings object
        """
        if self._embeddings is None:
            # Initialize HuggingFace embeddings with sentence-transformers
            self._embeddings = HuggingFaceEmbeddings(
                model_name=self.model_name,
                model_kwargs={'device': 'cpu'},  # Change to 'cuda' if GPU available
                encode_kwargs={'normalize_embeddings': True}  # Normalize for better similarity
            )
        return self._embeddings
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a list of documents
        
        Args:
            texts (List[str]): List of texts to embed
            
        Returns:
            List[List[float]]: List of embedding vectors
        """
        try:
            return self.embeddings.embed_documents(texts)
        except Exception as e:
            raise Exception(f"Error embedding documents: {str(e)}")
    
    def embed_query(self, text: str) -> List[float]:
        """
        Generate embedding for a single query
        
        Args:
            text (str): Query text to embed
            
        Returns:
            List[float]: Embedding vector
        """
        try:
            return self.embeddings.embed_query(text)
        except Exception as e:
            raise Exception(f"Error embedding query: {str(e)}")
    
    def get_embeddings(self):
        """
        Get the embeddings object for use with vector stores
        
        Returns:
            HuggingFaceEmbeddings: Embeddings object
        """
        return self.embeddings


# Create a singleton instance (but don't load the model yet)
embedding_model = EmbeddingModel()

