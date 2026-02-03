"""
RAG Chain - Retrieval Augmented Generation chain
Combines retrieval with LLM for question answering
"""
from typing import Dict
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from src.retriever.similarity_search import similarity_search
from src.config.settings import settings
from src.utils.logger import get_logger

# Initialize logger
logger = get_logger(__name__)


class RAGChain:
    """RAG Chain for question answering with context retrieval"""
    
    def __init__(self):
        """Initialize RAG chain with LLM and retriever"""
        try:
            # Initialize OpenAI LLM (CanopyWave compatible)
            self.llm = ChatOpenAI(
                api_key=settings.OPENAI_API_KEY,
                base_url=settings.OPENAI_BASE_URL,
                model=settings.OPENAI_MODEL,
                temperature=settings.OPENAI_TEMPERATURE,
                max_tokens=settings.OPENAI_MAX_TOKENS
            )
            
            # Create prompt template
            self.prompt = PromptTemplate(
                input_variables=["context", "question"],
                template=settings.SYSTEM_PROMPT
            )
            
            logger.info("RAG Chain initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing RAG Chain: {str(e)}")
            raise
    
    def generate_response(self, question: str, k: int = None, sources: list = None) -> Dict:
        """
        Generate response for user question using RAG
        
        Args:
            question (str): User's question
            k (int, optional): Number of context documents to retrieve
            sources (list, optional): List of sources to filter by
            
        Returns:
            Dict: Response containing answer, context, and sources
        """
        try:
            logger.info(f"Generating response for question: {question[:100]}...")
            
            # Step 1: Retrieve relevant context (with optional filtering)
            context = similarity_search.get_context_for_query(question, k=k, sources=sources)
            
            # Step 2: Generate answer using LLM
            formatted_prompt = self.prompt.format(context=context, question=question)
            response = self.llm.invoke(formatted_prompt)
            
            # Step 3: Get source documents for transparency (with optional filtering)
            source_docs = similarity_search.search_with_scores(question, k=k, sources=sources)
            
            # Format response
            result = {
                'question': question,
                'answer': response.content.strip() if hasattr(response, 'content') else str(response).strip(),
                'context': context,
                'sources': [
                    {
                        'content': doc['content'][:200] + '...' if len(doc['content']) > 200 else doc['content'],
                        'source': doc['metadata'].get('source', 'Unknown'),
                        'score': round(doc['similarity_score'], 4)
                    }
                    for doc in source_docs
                ],
                'num_sources': len(source_docs)
            }
            
            logger.info(f"Response generated successfully with {len(source_docs)} sources")
            
            return result
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            # Handle case when no API key or LLM error
            if not settings.OPENAI_API_KEY:
                return {
                    'question': question,
                    'answer': 'OpenAI API key not configured. Please set OPENAI_API_KEY in environment.',
                    'context': '',
                    'sources': [],
                    'error': 'missing_api_key'
                }
            raise Exception(f"Error generating response: {str(e)}")
    
    def simple_query(self, question: str) -> str:
        """
        Simple query that returns only the answer
        
        Args:
            question (str): User's question
            
        Returns:
            str: Answer text
        """
        result = self.generate_response(question)
        return result.get('answer', 'Sorry, I could not generate an answer.')


# Create a singleton instance
rag_chain = RAGChain()
