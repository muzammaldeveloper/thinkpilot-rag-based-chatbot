"""
PDF Loader - Extract text from PDF files
"""
from typing import List
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


class PDFLoaderService:
    """Service to load and extract text from PDF files"""
    
    def __init__(self):
        pass
    
    def load_pdf(self, file_path: str) -> List[Document]:
        """
        Load and extract text from a PDF file
        
        Args:
            file_path (str): Path to the PDF file
            
        Returns:
            List[Document]: List of Document objects containing extracted text
        """
        try:
            # PyPDFLoader automatically splits by pages
            loader = PyPDFLoader(file_path)
            documents = loader.load()
            
            # Add metadata
            for i, doc in enumerate(documents):
                doc.metadata['source'] = file_path
                doc.metadata['page'] = i + 1
                doc.metadata['source_type'] = 'pdf'
            
            return documents
            
        except Exception as e:
            raise Exception(f"Error loading PDF: {str(e)}")
    
    def validate_pdf(self, file_path: str) -> bool:
        """
        Validate if file is a valid PDF
        
        Args:
            file_path (str): Path to the PDF file
            
        Returns:
            bool: True if valid PDF, False otherwise
        """
        try:
            with open(file_path, 'rb') as f:
                header = f.read(4)
                # PDF files start with %PDF
                return header == b'%PDF'
        except:
            return False
