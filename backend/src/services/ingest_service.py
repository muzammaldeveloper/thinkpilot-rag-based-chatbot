"""
Ingest Service - Handle document ingestion and processing
"""
import os
from typing import Dict, List
from werkzeug.datastructures import FileStorage
from langchain_core.documents import Document

from src.loader.pdf_loader import PDFLoaderService
from src.loader.image_loader import ImageLoaderService
from src.loader.txt_loader import TxtLoaderService
from src.loader.web_loader import WebLoaderService
from src.loader.youtube_loader import YouTubeLoaderService
from src.processors.text_processor import TextProcessor
from src.vectorstore.chroma_store import chroma_store
from src.config.settings import settings
from src.utils.helpers import get_file_extension
from src.utils.logger import get_logger

# Initialize logger
logger = get_logger(__name__)


class IngestService:
    """Service to ingest documents from multiple sources"""
    
    def __init__(self):
        """Initialize ingest service with loaders and processors"""
        self.pdf_loader = PDFLoaderService()
        self.image_loader = ImageLoaderService()
        self.txt_loader = TxtLoaderService()
        self.web_loader = WebLoaderService()
        self.youtube_loader = YouTubeLoaderService()
        self.text_processor = TextProcessor()
    
    def ingest_file(self, file: FileStorage) -> Dict:
        """
        Ingest a file (PDF, image, or text)
        
        Args:
            file (FileStorage): Uploaded file
            
        Returns:
            Dict: Result with status and metadata
        """
        filepath = None
        try:
            # Save file temporarily
            filename = file.filename
            filepath = os.path.join(settings.UPLOAD_FOLDER, filename)
            file.save(filepath)
            
            logger.info(f"Processing file: {filename}")
            
            # Determine file type and load
            extension = get_file_extension(filename)
            documents = []
            
            if extension == 'pdf':
                documents = self.pdf_loader.load_pdf(filepath)
            elif extension in ['jpeg', 'jpg', 'png', 'gif', 'tiff', 'bmp']:
                documents = self.image_loader.load_image(filepath)
            elif extension == 'txt':
                documents = self.txt_loader.load_txt(filepath)
            else:
                raise Exception(f"Unsupported file type: {extension}")
            
            # Validate documents
            if not documents:
                raise Exception("No content could be extracted from the file")
            
            # Process documents (clean and chunk)
            processed_docs = self.text_processor.process_documents(documents)
            
            # Add to vector store
            doc_ids = chroma_store.add_documents(processed_docs)
            
            logger.info(f"Successfully ingested {filename}: {len(processed_docs)} chunks created")
            
            return {
                'success': True,
                'message': f'File ingested successfully: {filename}',
                'filename': filename,
                'file_type': extension,
                'num_chunks': len(processed_docs),
                'doc_ids': doc_ids
            }
            
        except Exception as e:
            logger.error(f"Error ingesting file: {str(e)}")
            raise Exception(f"Error ingesting file: {str(e)}")
    
    def ingest_web_url(self, url: str) -> Dict:
        """
        Ingest content from a web URL
        
        Args:
            url (str): Web URL
            
        Returns:
            Dict: Result with status and metadata
        """
        try:
            logger.info(f"Processing web URL: {url}")
            
            # Load web page
            documents = self.web_loader.load_web_page(url)
            
            # Validate documents
            if not documents:
                raise Exception("No content could be extracted from the web page")
            
            # Process documents
            processed_docs = self.text_processor.process_documents(documents)
            
            # Add to vector store
            doc_ids = chroma_store.add_documents(processed_docs)
            
            logger.info(f"Successfully ingested web URL: {len(processed_docs)} chunks created")
            
            return {
                'success': True,
                'message': f'Web content ingested successfully',
                'url': url,
                'num_chunks': len(processed_docs),
                'doc_ids': doc_ids
            }
            
        except Exception as e:
            logger.error(f"Error ingesting web URL: {str(e)}")
            raise Exception(f"Error ingesting web URL: {str(e)}")
    
    def ingest_youtube_url(self, url: str) -> Dict:
        """
        Ingest transcript from a YouTube URL
        
        Args:
            url (str): YouTube URL
            
        Returns:
            Dict: Result with status and metadata
        """
        try:
            logger.info(f"Processing YouTube URL: {url}")
            
            # Load YouTube transcript
            documents = self.youtube_loader.load_youtube_transcript(url)
            
            # Validate documents
            if not documents:
                raise Exception("No transcript could be extracted from the YouTube video")
            
            # Process documents
            processed_docs = self.text_processor.process_documents(documents)
            
            # Add to vector store
            doc_ids = chroma_store.add_documents(processed_docs)
            
            logger.info(f"Successfully ingested YouTube video: {len(processed_docs)} chunks created")
            
            return {
                'success': True,
                'message': f'YouTube content ingested successfully',
                'url': url,
                'num_chunks': len(processed_docs),
                'doc_ids': doc_ids
            }
            
        except Exception as e:
            logger.error(f"Error ingesting YouTube URL: {str(e)}")
            raise Exception(f"Error ingesting YouTube URL: {str(e)}")
    
    def get_stats(self) -> Dict:
        """
        Get statistics about ingested documents
        
        Returns:
            Dict: Statistics about the vector store
        """
        try:
            count = chroma_store.get_count()
            
            return {
                'success': True,
                'total_documents': count,
                'collection_name': settings.COLLECTION_NAME
            }
            
        except Exception as e:
            raise Exception(f"Error getting stats: {str(e)}")
    
    def get_all_documents(self) -> Dict:
        """
        Get all unique documents/sources from the vector store
        
        Returns:
            Dict: List of all documents with metadata
        """
        try:
            sources = chroma_store.get_all_sources()
            
            return {
                'success': True,
                'documents': sources,
                'total_sources': len(sources),
                'total_chunks': sum(s['chunk_count'] for s in sources)
            }
            
        except Exception as e:
            logger.error(f"Error getting documents: {str(e)}")
            raise Exception(f"Error getting documents: {str(e)}")
    
    def delete_document(self, source: str) -> Dict:
        """
        Delete all chunks from a specific document/source
        
        Args:
            source (str): The source path/URL to delete
            
        Returns:
            Dict: Result of deletion
        """
        try:
            if not source:
                raise Exception("Source is required")
            
            result = chroma_store.delete_by_source(source)
            
            logger.info(f"Document deleted: {source}")
            
            return {
                'success': True,
                **result
            }
            
        except Exception as e:
            logger.error(f"Error deleting document: {str(e)}")
            raise Exception(f"Error deleting document: {str(e)}")


# Create a singleton instance
ingest_service = IngestService()
