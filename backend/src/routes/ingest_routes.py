"""
Ingest Routes - API endpoints for document ingestion
Handles file uploads, web URLs, and YouTube transcripts
"""
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from marshmallow import Schema, fields, ValidationError

from src.services.ingest_service import ingest_service
from src.config.settings import settings
from src.utils.helpers import get_file_extension


# Create Blueprint
ingest_bp = Blueprint('ingest', __name__, url_prefix='/api/ingest')


# Validation Schemas using Marshmallow
class URLSchema(Schema):
    """Schema for URL validation"""
    url = fields.Url(required=True, error_messages={'required': 'URL is required'})


# Helper function to validate file
def validate_file(file):
    """
    Validate uploaded file
    
    Args:
        file: Uploaded file object
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not file or file.filename == '':
        return False, 'No file selected'
    
    extension = get_file_extension(file.filename)
    
    # Combine all allowed extensions
    allowed_extensions = (
        settings.ALLOWED_IMAGE_EXTENSIONS | 
        settings.ALLOWED_DOCUMENT_EXTENSIONS
    )
    
    if extension not in allowed_extensions:
        return False, f'File type not allowed. Allowed types: {", ".join(allowed_extensions)}'
    
    return True, None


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


@ingest_bp.route('/upload', methods=['POST'])
@handle_errors
def upload_file():
    """
    Upload and ingest a file (PDF, image, or text)
    
    Returns:
        JSON response with ingestion status
    """
    # Check if file is in request
    if 'file' not in request.files:
        return jsonify({
            'success': False,
            'error': 'No file provided'
        }), 400
    
    file = request.files['file']
    
    # Validate file
    is_valid, error_msg = validate_file(file)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': error_msg
        }), 400
    
    # Secure filename
    file.filename = secure_filename(file.filename)
    
    # Ingest file
    result = ingest_service.ingest_file(file)
    
    return jsonify(result), 200


@ingest_bp.route('/web', methods=['POST'])
@handle_errors
def ingest_web():
    """
    Ingest content from a web URL
    
    Expected JSON:
        {
            "url": "https://example.com"
        }
    
    Returns:
        JSON response with ingestion status
    """
    # Get JSON data
    data = request.get_json()
    
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400
    
    # Validate using Marshmallow schema
    schema = URLSchema()
    validated_data = schema.load(data)
    
    url = validated_data['url']
    
    # Ingest web content
    result = ingest_service.ingest_web_url(url)
    
    return jsonify(result), 200


@ingest_bp.route('/youtube', methods=['POST'])
@handle_errors
def ingest_youtube():
    """
    Ingest transcript from a YouTube URL
    
    Expected JSON:
        {
            "url": "https://www.youtube.com/watch?v=..."
        }
    
    Returns:
        JSON response with ingestion status
    """
    # Get JSON data
    data = request.get_json()
    
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400
    
    # Validate using Marshmallow schema
    schema = URLSchema()
    validated_data = schema.load(data)
    
    url = validated_data['url']
    
    # Additional validation for YouTube URL
    if 'youtube.com' not in url and 'youtu.be' not in url:
        return jsonify({
            'success': False,
            'error': 'Invalid YouTube URL'
        }), 400
    
    # Ingest YouTube content
    result = ingest_service.ingest_youtube_url(url)
    
    return jsonify(result), 200


@ingest_bp.route('/stats', methods=['GET'])
@handle_errors
def get_stats():
    """
    Get statistics about ingested documents
    
    Returns:
        JSON response with document count and collection info
    """
    result = ingest_service.get_stats()
    
    return jsonify(result), 200


@ingest_bp.route('/documents', methods=['GET'])
@handle_errors
def get_documents():
    """
    Get all unique documents/sources from the vector store
    
    Returns:
        JSON response with list of documents and metadata
    """
    result = ingest_service.get_all_documents()
    
    return jsonify(result), 200


@ingest_bp.route('/documents', methods=['DELETE'])
@handle_errors
def delete_document():
    """
    Delete all chunks from a specific document/source
    
    Expected JSON:
        {
            "source": "/path/to/file.pdf" or "https://example.com"
        }
    
    Returns:
        JSON response with deletion status
    """
    # Get JSON data
    data = request.get_json()
    
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400
    
    source = data.get('source')
    
    if not source:
        return jsonify({
            'success': False,
            'error': 'Source is required'
        }), 400
    
    # Delete document
    result = ingest_service.delete_document(source)
    
    return jsonify(result), 200


