"""
ChromaDB Vector Store - Store and retrieve document embeddings
"""
from typing import List
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from src.embeddings.embedding_model import embedding_model
from src.config.settings import settings
from src.utils.logger import get_logger

# Initialize logger
logger = get_logger(__name__)


class ChromaStore:
    """Service to manage ChromaDB vector store"""
    
    def __init__(self):
        """Initialize ChromaDB vector store"""
        self.persist_directory = settings.CHROMA_DB_PATH
        self.collection_name = settings.COLLECTION_NAME
        self.embeddings = embedding_model.get_embeddings()
        self.vectorstore = None
        
        # Load existing vectorstore or create new one
        self._initialize_vectorstore()
    
    def _initialize_vectorstore(self):
        """Initialize or load existing vectorstore"""
        try:
            # Try to load existing vectorstore
            self.vectorstore = Chroma(
                collection_name=self.collection_name,
                embedding_function=self.embeddings,
                persist_directory=self.persist_directory
            )
            logger.info(f"ChromaDB vectorstore initialized: {self.collection_name}")
        except Exception as e:
            logger.warning(f"Could not load existing vectorstore, creating new one: {str(e)}")
            # If loading fails, create new vectorstore
            self.vectorstore = Chroma(
                collection_name=self.collection_name,
                embedding_function=self.embeddings,
                persist_directory=self.persist_directory
            )
            logger.info(f"New ChromaDB vectorstore created: {self.collection_name}")
    
    def add_documents(self, documents: List[Document]) -> List[str]:
        """
        Add documents to the vector store
        
        Args:
            documents (List[Document]): List of documents to add
            
        Returns:
            List[str]: List of document IDs
        """
        try:
            # Add documents to vectorstore
            ids = self.vectorstore.add_documents(documents)
            
            # Persist to disk
            self.vectorstore.persist()
            
            return ids
            
        except Exception as e:
            raise Exception(f"Error adding documents to vector store: {str(e)}")
    
    def similarity_search(self, query: str, k: int = None) -> List[Document]:
        """
        Search for similar documents
        
        Args:
            query (str): Query text
            k (int): Number of documents to return
            
        Returns:
            List[Document]: List of similar documents
        """
        try:
            k = k or settings.SIMILARITY_TOP_K
            
            # Perform similarity search
            results = self.vectorstore.similarity_search(query, k=k)
            
            return results
            
        except Exception as e:
            raise Exception(f"Error performing similarity search: {str(e)}")
    
    def similarity_search_with_score(self, query: str, k: int = None) -> List[tuple]:
        """
        Search for similar documents with similarity scores
        
        Args:
            query (str): Query text
            k (int): Number of documents to return
            
        Returns:
            List[tuple]: List of (Document, score) tuples
        """
        try:
            k = k or settings.SIMILARITY_TOP_K
            
            # Perform similarity search with scores
            results = self.vectorstore.similarity_search_with_score(query, k=k)
            
            # Filter by threshold
            filtered_results = [
                (doc, score) for doc, score in results 
                if score >= settings.SIMILARITY_THRESHOLD
            ]
            
            return filtered_results
            
        except Exception as e:
            raise Exception(f"Error performing similarity search: {str(e)}")
    
    def get_vectorstore(self):
        """
        Get the vectorstore instance
        
        Returns:
            Chroma: ChromaDB vectorstore instance
        """
        return self.vectorstore
    
    def delete_collection(self):
        """Delete the entire collection"""
        try:
            self.vectorstore.delete_collection()
            self._initialize_vectorstore()
        except Exception as e:
            raise Exception(f"Error deleting collection: {str(e)}")
    
    def get_count(self) -> int:
        """
        Get the number of documents in the vectorstore
        
        Returns:
            int: Number of documents
        """
        try:
            return self.vectorstore._collection.count()
        except:
            return 0
    
    def get_all_sources(self) -> list:
        """
        Get all unique sources (documents) from the vectorstore
        
        Returns:
            list: List of unique source documents with metadata
        """
        try:
            collection = self.vectorstore._collection
            
            # Get all documents with metadata
            results = collection.get(include=['metadatas'])
            
            if not results or not results.get('metadatas'):
                return []
            
            # Extract unique sources
            sources_dict = {}
            for i, metadata in enumerate(results['metadatas']):
                source = metadata.get('source', 'Unknown')
                source_type = metadata.get('source_type', 'unknown')
                doc_id = results['ids'][i] if results.get('ids') else None
                
                if source not in sources_dict:
                    sources_dict[source] = {
                        'source': source,
                        'source_type': source_type,
                        'chunk_count': 1,
                        'doc_ids': [doc_id] if doc_id else []
                    }
                else:
                    sources_dict[source]['chunk_count'] += 1
                    if doc_id:
                        sources_dict[source]['doc_ids'].append(doc_id)
            
            return list(sources_dict.values())
            
        except Exception as e:
            logger.error(f"Error getting all sources: {str(e)}")
            return []
    
    def delete_by_source(self, source: str) -> dict:
        """
        Delete all documents from a specific source
        
        Args:
            source (str): The source path/URL to delete
            
        Returns:
            dict: Result with number of deleted documents
        """
        try:
            collection = self.vectorstore._collection
            
            # Get all documents with this source
            results = collection.get(
                where={"source": source},
                include=['metadatas']
            )
            
            if not results or not results.get('ids'):
                return {'deleted_count': 0, 'message': 'No documents found for this source'}
            
            doc_ids = results['ids']
            deleted_count = len(doc_ids)
            
            # Delete documents by IDs
            collection.delete(ids=doc_ids)
            
            logger.info(f"Deleted {deleted_count} documents from source: {source}")
            
            return {
                'deleted_count': deleted_count,
                'source': source,
                'message': f'Successfully deleted {deleted_count} chunks'
            }
            
        except Exception as e:
            logger.error(f"Error deleting documents by source: {str(e)}")
            raise Exception(f"Error deleting documents: {str(e)}")
    
    def similarity_search_filtered(self, query: str, sources: list = None, k: int = None) -> List[Document]:
        """
        Search for similar documents with optional source filtering
        
        Args:
            query (str): Query text
            sources (list): List of sources to filter by (optional)
            k (int): Number of documents to return
            
        Returns:
            List[Document]: List of similar documents
        """
        try:
            k = k or settings.SIMILARITY_TOP_K
            
            if sources and len(sources) > 0:
                # Filter by specific sources
                filter_dict = {"source": {"$in": sources}}
                results = self.vectorstore.similarity_search(query, k=k, filter=filter_dict)
            else:
                # No filter, search all
                results = self.vectorstore.similarity_search(query, k=k)
            
            return results
            
        except Exception as e:
            logger.error(f"Error performing filtered similarity search: {str(e)}")
            raise Exception(f"Error performing similarity search: {str(e)}")
    
    def similarity_search_with_score_filtered(self, query: str, sources: list = None, k: int = None) -> List[tuple]:
        """
        Search for similar documents with scores and optional source filtering
        
        Args:
            query (str): Query text
            sources (list): List of sources to filter by (optional)
            k (int): Number of documents to return
            
        Returns:
            List[tuple]: List of (Document, score) tuples
        """
        try:
            k = k or settings.SIMILARITY_TOP_K
            
            if sources and len(sources) > 0:
                # Filter by specific sources
                filter_dict = {"source": {"$in": sources}}
                results = self.vectorstore.similarity_search_with_score(query, k=k, filter=filter_dict)
            else:
                # No filter, search all
                results = self.vectorstore.similarity_search_with_score(query, k=k)
            
            # Filter by threshold
            filtered_results = [
                (doc, score) for doc, score in results 
                if score >= settings.SIMILARITY_THRESHOLD
            ]
            
            return filtered_results
            
        except Exception as e:
            logger.error(f"Error performing filtered similarity search: {str(e)}")
            raise Exception(f"Error performing similarity search: {str(e)}")


# Create a singleton instance
chroma_store = ChromaStore()
