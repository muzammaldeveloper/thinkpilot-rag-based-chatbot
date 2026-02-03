"""
Text Processor - Clean and chunk text documents
"""
from typing import List
import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from src.config.settings import settings


class TextProcessor:
    """Service to clean and chunk text for RAG processing"""
    
    def __init__(self, chunk_size: int = None, chunk_overlap: int = None):
        """
        Initialize text processor
        
        Args:
            chunk_size (int): Size of each text chunk
            chunk_overlap (int): Number of overlapping characters between chunks
        """
        self.chunk_size = chunk_size or settings.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or settings.CHUNK_OVERLAP
        
        # Initialize text splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text
        
        Args:
            text (str): Raw text to clean
            
        Returns:
            str: Cleaned text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep punctuation
        text = re.sub(r'[^\w\s.,!?;:\-\(\)\[\]\'\"\/]', '', text)
        
        # Remove multiple consecutive punctuation
        text = re.sub(r'([.,!?;:])\1+', r'\1', text)
        
        # Strip leading/trailing whitespace
        text = text.strip()
        
        return text
    
    def chunk_documents(self, documents: List[Document]) -> List[Document]:
        """
        Split documents into smaller chunks with overlap
        
        Args:
            documents (List[Document]): List of documents to chunk
            
        Returns:
            List[Document]: List of chunked documents
        """
        try:
            # Clean text in each document
            for doc in documents:
                doc.page_content = self.clean_text(doc.page_content)
            
            # Split documents into chunks
            chunked_docs = self.text_splitter.split_documents(documents)
            
            # Add chunk metadata
            for i, chunk in enumerate(chunked_docs):
                chunk.metadata['chunk_id'] = i
                chunk.metadata['chunk_size'] = len(chunk.page_content)
            
            return chunked_docs
            
        except Exception as e:
            raise Exception(f"Error chunking documents: {str(e)}")
    
    def process_documents(self, documents: List[Document]) -> List[Document]:
        """
        Complete processing pipeline: clean and chunk documents
        
        Args:
            documents (List[Document]): Raw documents to process
            
        Returns:
            List[Document]: Processed and chunked documents
        """
        # Filter out empty documents
        documents = [doc for doc in documents if doc.page_content.strip()]
        
        if not documents:
            raise Exception("No valid documents to process")
        
        # Chunk the documents
        processed_docs = self.chunk_documents(documents)
        
        return processed_docs
