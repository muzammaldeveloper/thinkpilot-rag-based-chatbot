"""
Similarity Search - Retrieve relevant documents from vector store
"""
from typing import List, Dict, Optional
from langchain_core.documents import Document
from src.vectorstore.chroma_store import chroma_store
from src.config.settings import settings


class SimilaritySearchService:
    """Service to perform similarity search on vector store"""
    
    def __init__(self):
        """Initialize similarity search service"""
        self.vectorstore = chroma_store.get_vectorstore()
        self.top_k = settings.SIMILARITY_TOP_K
    
    def search(self, query: str, k: int = None, sources: Optional[List[str]] = None) -> List[Document]:
        """
        Search for similar documents
        
        Args:
            query (str): User query
            k (int): Number of results to return
            sources (list): Optional list of sources to filter by
            
        Returns:
            List[Document]: List of relevant documents
        """
        try:
            k = k or self.top_k
            
            # Perform similarity search (with or without filter)
            if sources:
                results = chroma_store.similarity_search_filtered(query, sources=sources, k=k)
            else:
                results = chroma_store.similarity_search(query, k=k)
            
            return results
            
        except Exception as e:
            raise Exception(f"Error in similarity search: {str(e)}")
    
    def search_with_scores(self, query: str, k: int = None, sources: Optional[List[str]] = None) -> List[Dict]:
        """
        Search for similar documents with relevance scores
        
        Args:
            query (str): User query
            k (int): Number of results to return
            sources (list): Optional list of sources to filter by
            
        Returns:
            List[Dict]: List of dictionaries with document and score
        """
        try:
            k = k or self.top_k
            
            # Perform similarity search with scores (with or without filter)
            if sources:
                results = chroma_store.similarity_search_with_score_filtered(query, sources=sources, k=k)
            else:
                results = chroma_store.similarity_search_with_score(query, k=k)
            
            # Format results
            formatted_results = []
            for doc, score in results:
                formatted_results.append({
                    'content': doc.page_content,
                    'metadata': doc.metadata,
                    'similarity_score': float(score)
                })
            
            return formatted_results
            
        except Exception as e:
            raise Exception(f"Error in similarity search: {str(e)}")
    
    def get_context_for_query(self, query: str, k: int = None, sources: Optional[List[str]] = None) -> str:
        """
        Get formatted context string for RAG
        
        Args:
            query (str): User query
            k (int): Number of results to retrieve
            sources (list): Optional list of sources to filter by
            
        Returns:
            str: Formatted context string
        """
        try:
            # Search for relevant documents
            results = self.search(query, k=k, sources=sources)
            
            if not results:
                return "No relevant context found."
            
            # Combine document contents into context
            context_parts = []
            for i, doc in enumerate(results, 1):
                source = doc.metadata.get('source', 'Unknown')
                content = doc.page_content
                context_parts.append(f"[Source {i}: {source}]\n{content}")
            
            context = "\n\n".join(context_parts)
            
            return context
            
        except Exception as e:
            raise Exception(f"Error getting context: {str(e)}")


# Create a singleton instance
similarity_search = SimilaritySearchService()
