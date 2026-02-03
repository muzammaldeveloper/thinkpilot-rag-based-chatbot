"""
Chat Service - Handle chat and question answering
"""
from typing import Dict
from src.chains.rag_chain import rag_chain
from src.retriever.similarity_search import similarity_search
from src.utils.logger import get_logger

# Initialize logger
logger = get_logger(__name__)


class ChatService:
    """Service to handle chat interactions and Q&A"""
    
    def __init__(self):
        """Initialize chat service"""
        self.rag_chain = rag_chain
        self.similarity_search = similarity_search
    
    def answer_question(self, question: str, top_k: int = None, sources: list = None) -> Dict:
        """
        Answer a user question using RAG
        
        Args:
            question (str): User's question
            top_k (int): Number of context documents to use
            sources (list): Optional list of sources to filter by
            
        Returns:
            Dict: Response with answer and sources
        """
        try:
            # Validate input
            if not question or not question.strip():
                raise Exception("Question cannot be empty")
            
            logger.info(f"Answering question: {question[:100]}...")
            if sources:
                logger.info(f"Filtering by sources: {sources}")
            
            # Generate response using RAG chain
            response = self.rag_chain.generate_response(question, k=top_k, sources=sources)
            
            logger.info(f"Successfully answered question with {response.get('num_sources', 0)} sources")
            
            return {
                'success': True,
                'question': response['question'],
                'answer': response['answer'],
                'sources': response['sources'],
                'num_sources': response['num_sources'],
                'filtered_sources': sources if sources else []
            }
            
        except Exception as e:
            logger.error(f"Error answering question: {str(e)}")
            raise Exception(f"Error answering question: {str(e)}")
    
    def search_context(self, query: str, top_k: int = None, sources: list = None) -> Dict:
        """
        Search for relevant context without generating answer
        
        Args:
            query (str): Search query
            top_k (int): Number of results to return
            sources (list): Optional list of sources to filter by
            
        Returns:
            Dict: Search results with similarity scores
        """
        try:
            # Validate input
            if not query or not query.strip():
                raise Exception("Query cannot be empty")
            
            logger.info(f"Searching context for: {query[:100]}...")
            if sources:
                logger.info(f"Filtering by sources: {sources}")
            
            # Search for similar documents
            results = self.similarity_search.search_with_scores(query, k=top_k, sources=sources)
            
            logger.info(f"Found {len(results)} relevant documents")
            
            return {
                'success': True,
                'query': query,
                'results': results,
                'num_results': len(results),
                'filtered_sources': sources if sources else []
            }
            
        except Exception as e:
            logger.error(f"Error searching context: {str(e)}")
            raise Exception(f"Error searching context: {str(e)}")


# Create a singleton instance
chat_service = ChatService()
