"""
Text Loader - Load text from .txt files
"""
from typing import List
from langchain_community.document_loaders import TextLoader
from langchain_core.documents import Document


class TxtLoaderService:
    """Service to load text from .txt files"""
    
    def __init__(self):
        pass
    
    def load_txt(self, file_path: str) -> List[Document]:
        """
        Load text from a .txt file
        
        Args:
            file_path (str): Path to the text file
            
        Returns:
            List[Document]: List containing Document with file content
        """
        try:
            # Use LangChain's TextLoader
            loader = TextLoader(file_path, encoding='utf-8')
            documents = loader.load()
            
            # Add metadata
            for doc in documents:
                doc.metadata['source'] = file_path
                doc.metadata['source_type'] = 'txt'
            
            return documents
            
        except Exception as e:
            raise Exception(f"Error loading text file: {str(e)}")
