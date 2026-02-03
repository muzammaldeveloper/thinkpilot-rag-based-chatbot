"""
System Health Check Endpoint
Comprehensive health check for all components
"""
from flask import Blueprint, jsonify
import os

health_bp = Blueprint('health', __name__)


@health_bp.route('/api/health/full', methods=['GET'])
def full_health_check():
    """
    Comprehensive health check for all system components
    
    Returns:
        JSON response with health status of all components
    """
    health_status = {
        'overall': 'healthy',
        'components': {},
        'warnings': [],
        'errors': []
    }
    
    # Check Flask
    try:
        health_status['components']['flask'] = {'status': 'healthy', 'version': 'OK'}
    except Exception as e:
        health_status['components']['flask'] = {'status': 'unhealthy', 'error': str(e)}
        health_status['errors'].append(f"Flask: {str(e)}")
    
    # Check Configuration
    try:
        from src.config.settings import settings
        health_status['components']['configuration'] = {
            'status': 'healthy',
            'api_key_set': bool(settings.OPENAI_API_KEY),
            'model': settings.OPENAI_MODEL
        }
        if not settings.OPENAI_API_KEY:
            health_status['warnings'].append("OpenAI API key not configured")
    except Exception as e:
        health_status['components']['configuration'] = {'status': 'unhealthy', 'error': str(e)}
        health_status['errors'].append(f"Configuration: {str(e)}")
    
    # Check Embedding Model
    try:
        from src.embeddings.embedding_model import embedding_model
        health_status['components']['embedding_model'] = {
            'status': 'healthy',
            'model': embedding_model.model_name
        }
    except Exception as e:
        health_status['components']['embedding_model'] = {'status': 'unhealthy', 'error': str(e)}
        health_status['errors'].append(f"Embedding Model: {str(e)}")
    
    # Check Vector Store
    try:
        from src.vectorstore.chroma_store import chroma_store
        count = chroma_store.get_count()
        health_status['components']['vector_store'] = {
            'status': 'healthy',
            'document_count': count,
            'collection': chroma_store.collection_name
        }
    except Exception as e:
        health_status['components']['vector_store'] = {'status': 'degraded', 'error': str(e)}
        health_status['warnings'].append(f"Vector Store: {str(e)}")
    
    # Check Loaders
    try:
        from src.loader.pdf_loader import PDFLoaderService
        from src.loader.image_loader import ImageLoaderService
        from src.loader.web_loader import WebLoaderService
        from src.loader.youtube_loader import YouTubeLoaderService
        
        health_status['components']['loaders'] = {
            'status': 'healthy',
            'available': ['pdf', 'image', 'text', 'web', 'youtube']
        }
    except Exception as e:
        health_status['components']['loaders'] = {'status': 'degraded', 'error': str(e)}
        health_status['warnings'].append(f"Loaders: {str(e)}")
    
    # Check RAG Chain
    try:
        from src.chains.rag_chain import rag_chain
        health_status['components']['rag_chain'] = {
            'status': 'healthy',
            'llm_model': rag_chain.llm.model_name
        }
    except Exception as e:
        health_status['components']['rag_chain'] = {'status': 'unhealthy', 'error': str(e)}
        health_status['errors'].append(f"RAG Chain: {str(e)}")
    
    # Check Services
    try:
        from src.services.ingest_service import ingest_service
        from src.services.chat_service import chat_service
        health_status['components']['services'] = {
            'status': 'healthy',
            'available': ['ingest', 'chat']
        }
    except Exception as e:
        health_status['components']['services'] = {'status': 'unhealthy', 'error': str(e)}
        health_status['errors'].append(f"Services: {str(e)}")
    
    # Check Directories
    try:
        from src.config.settings import settings
        dirs_status = {}
        for dir_name, dir_path in [
            ('uploads', settings.UPLOAD_FOLDER),
            ('chroma_db', settings.CHROMA_DB_PATH),
            ('logs', os.path.join(os.path.dirname(__file__), '..', 'src', 'logs'))
        ]:
            dirs_status[dir_name] = os.path.exists(dir_path)
        
        health_status['components']['directories'] = {
            'status': 'healthy' if all(dirs_status.values()) else 'degraded',
            'directories': dirs_status
        }
    except Exception as e:
        health_status['components']['directories'] = {'status': 'degraded', 'error': str(e)}
        health_status['warnings'].append(f"Directories: {str(e)}")
    
    # Determine overall health
    if health_status['errors']:
        health_status['overall'] = 'unhealthy'
        status_code = 503
    elif health_status['warnings']:
        health_status['overall'] = 'degraded'
        status_code = 200
    else:
        health_status['overall'] = 'healthy'
        status_code = 200
    
    return jsonify(health_status), status_code
