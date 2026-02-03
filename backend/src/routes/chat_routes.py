"""
Chat Routes - API endpoints for chatbot interactions
Handles question answering and context search
"""
from flask import Blueprint, request, jsonify
from marshmallow import Schema, fields, ValidationError

from src.services.chat_service import chat_service


# Create Blueprint
chat_bp = Blueprint('chat', __name__, url_prefix='/api/chat')


# Validation Schemas using Marshmallow
class QuestionSchema(Schema):
    """Schema for question validation"""
    question = fields.Str(required=True, error_messages={'required': 'Question is required'})
    top_k = fields.Int(required=False, missing=5)
    sources = fields.List(fields.Str(), required=False, missing=None)


class SearchSchema(Schema):
    """Schema for search query validation"""
    query = fields.Str(required=True, error_messages={'required': 'Query is required'})
    top_k = fields.Int(required=False, missing=5)
    sources = fields.List(fields.Str(), required=False, missing=None)


# Error handler decorator
def handle_errors(f):
    """Decorator to handle errors gracefully"""
    def wrapper(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except ValidationError as e:
            # Marshmallow validation errors
            return jsonify({
                'success': False,
                'error': 'Validation error',
                'details': e.messages
            }), 400
        except Exception as e:
            # General errors - system won't crash
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500
    wrapper.__name__ = f.__name__
    return wrapper


@chat_bp.route('/ask', methods=['POST'])
@handle_errors
def ask_question():
    """
    Answer a user question using RAG
    
    Expected JSON:
        {
            "question": "What is machine learning?",
            "top_k": 5,  # optional, number of context docs to use
            "sources": ["file1.pdf", "https://example.com"]  # optional, filter by documents
        }
    
    Returns:
        JSON response with answer and sources
    """
    # Get JSON data
    data = request.get_json()
    
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400
    
    # Validate using Marshmallow schema
    schema = QuestionSchema()
    validated_data = schema.load(data)
    
    question = validated_data['question']
    top_k = validated_data.get('top_k', 5)
    sources = validated_data.get('sources', None)
    
    # Get answer from chat service
    result = chat_service.answer_question(question, top_k=top_k, sources=sources)
    
    return jsonify(result), 200


@chat_bp.route('/search', methods=['POST'])
@handle_errors
def search_context():
    """
    Search for relevant context without generating answer
    
    Expected JSON:
        {
            "query": "machine learning",
            "top_k": 5,  # optional
            "sources": ["file1.pdf"]  # optional, filter by documents
        }
    
    Returns:
        JSON response with search results and scores
    """
    # Get JSON data
    data = request.get_json()
    
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400
    
    # Validate using Marshmallow schema
    schema = SearchSchema()
    validated_data = schema.load(data)
    
    query = validated_data['query']
    top_k = validated_data.get('top_k', 5)
    sources = validated_data.get('sources', None)
    
    # Search context
    result = chat_service.search_context(query, top_k=top_k, sources=sources)
    
    return jsonify(result), 200


@chat_bp.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint
    
    Returns:
        JSON response indicating service status
    """
    return jsonify({
        'success': True,
        'message': 'Chat service is running',
        'service': 'chat'
    }), 200



