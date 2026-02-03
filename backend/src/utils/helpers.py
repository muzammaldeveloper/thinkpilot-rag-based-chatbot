"""
Helper utility functions
"""
import os
from typing import Optional


def get_file_extension(filename: str) -> str:
    """
    Get file extension from filename
    
    Args:
        filename (str): Name of the file
        
    Returns:
        str: File extension without dot
    """
    return filename.rsplit('.', 1)[1].lower() if '.' in filename else ''


def is_valid_file_type(filename: str, allowed_extensions: set) -> bool:
    """
    Check if file type is allowed
    
    Args:
        filename (str): Name of the file
        allowed_extensions (set): Set of allowed extensions
        
    Returns:
        bool: True if file type is allowed
    """
    extension = get_file_extension(filename)
    return extension in allowed_extensions


def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human readable format
    
    Args:
        size_bytes (int): Size in bytes
        
    Returns:
        str: Formatted size string
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def ensure_directory_exists(directory: str) -> None:
    """
    Create directory if it doesn't exist
    
    Args:
        directory (str): Directory path
    """
    os.makedirs(directory, exist_ok=True)


def validate_url(url: str) -> bool:
    """
    Basic URL validation
    
    Args:
        url (str): URL to validate
        
    Returns:
        bool: True if URL format is valid
    """
    return url.startswith('http://') or url.startswith('https://')
