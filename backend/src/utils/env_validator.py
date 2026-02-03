"""
Environment Configuration Validator
Validates required environment variables and configurations
"""
import os
from src.utils.logger import get_logger

logger = get_logger(__name__)


def validate_environment():
    """
    Validate required environment variables and configuration
    
    Returns:
        bool: True if all validations pass
    """
    warnings = []
    errors = []
    
    # Check API Key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        warnings.append("OPENAI_API_KEY not set. Using default key from settings.")
    elif len(api_key) < 10:
        warnings.append("OPENAI_API_KEY seems invalid (too short)")
    
    # Check Base URL
    base_url = os.getenv("OPENAI_BASE_URL")
    if not base_url:
        warnings.append("OPENAI_BASE_URL not set. Using default: https://inference.canopywave.io/v1")
    
    # Check if directories exist
    required_dirs = ['uploads', 'chroma_db', 'logs']
    for dir_name in required_dirs:
        dir_path = os.path.join(os.path.dirname(__file__), '..', dir_name)
        if not os.path.exists(dir_path):
            logger.info(f"Creating directory: {dir_name}")
            os.makedirs(dir_path, exist_ok=True)
    
    # Log warnings
    for warning in warnings:
        logger.warning(warning)
    
    # Log errors
    for error in errors:
        logger.error(error)
    
    if errors:
        logger.error("Environment validation failed!")
        return False
    
    logger.info("Environment validation passed")
    return True


# Run validation on import
validate_environment()
