"""
Main Flask Application Entry Point
Multi-Source RAG Chatbot Backend
"""
from flask import Flask, jsonify
from flask_cors import CORS
from src.routes.ingest_routes import ingest_bp
from src.routes.chat_routes import chat_bp
from src.routes.health_routes import health_bp
from src.utils.logger import get_logger
from src.utils.env_validator import validate_environment
from werkzeug.exceptions import HTTPException

# Initialize logger
logger = get_logger(__name__)

# Validate environment on startup
validate_environment()


def create_app():
    """
    Create and configure Flask application
    
    Returns:
        Flask: Configured Flask app instance
    """
    app = Flask(__name__)
    
    # Enable CORS for all routes with specific configuration
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",
            "methods": ["GET", "POST", "PUT", "DELETE"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # Set max file upload size (16MB)
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
    
    # Register blueprints
    app.register_blueprint(ingest_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(health_bp)
    
    # Global error handler
    @app.errorhandler(Exception)
    def handle_error(error):
        """Handle all exceptions gracefully"""
        logger.error(f"Unhandled exception: {str(error)}")
        
        if isinstance(error, HTTPException):
            return jsonify({
                'success': False,
                'error': error.description
            }), error.code
        
        return jsonify({
            'success': False,
            'error': 'An internal server error occurred'
        }), 500
    
    # Request size exceeded error handler
    @app.errorhandler(413)
    def request_entity_too_large(error):
        """Handle file size exceeded error"""
        return jsonify({
            'success': False,
            'error': 'File size exceeds maximum limit of 16MB'
        }), 413
    
    # Home route
    @app.route('/')
    def home():
        return {
            'message': 'Multi-Source RAG Chatbot API',
            'version': '1.0.0',
            'status': 'running',
            'endpoints': {
                'ingest': {
                    'upload': '/api/ingest/upload',
                    'web': '/api/ingest/web',
                    'youtube': '/api/ingest/youtube',
                    'stats': '/api/ingest/stats'
                },
                'chat': {
                    'ask': '/api/chat/ask',
                    'search': '/api/chat/search',
                    'health': '/api/chat/health'
                }
            }
        }
    
    # Health check route
    @app.route('/health')
    def health():
        return jsonify({
            'success': True,
            'status': 'healthy',
            'message': 'Application is running'
        }), 200
    
    logger.info("Application initialized successfully")
    
    return app


# Create app instance
app = create_app()

if __name__ == '__main__':
    logger.info("Starting Flask application...")
    app.run(host='0.0.0.0', port=5000, debug=True)

    