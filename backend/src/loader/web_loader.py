"""
Web Loader - Extract text and images from web URLs
"""
from typing import List
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.documents import Document
from bs4 import BeautifulSoup
import requests
import time


class WebLoaderService:
    """Service to extract content from web pages"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.timeout = 10
    
    def load_web_page(self, url: str) -> List[Document]:
        """
        Extract text content from a web page
        
        Args:
            url (str): URL of the web page
            
        Returns:
            List[Document]: List containing Document with extracted text
        """
        try:
            # Method 1: Try using LangChain's WebBaseLoader first (best for most sites)
            try:
                loader = WebBaseLoader(url)
                loader.requests_kwargs = {'headers': self.headers, 'timeout': self.timeout}
                documents = loader.load()
                
                # Add metadata
                for doc in documents:
                    doc.metadata['source'] = url
                    doc.metadata['source_type'] = 'web'
                    doc.metadata['extraction_method'] = 'WebBaseLoader'
                
                # Validate content
                if documents and documents[0].page_content.strip():
                    return documents
            except Exception as e:
                print(f"WebBaseLoader failed, trying manual extraction: {str(e)}")
            
            # Method 2: Manual extraction using BeautifulSoup (fallback)
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "meta", "link"]):
                script.decompose()
            
            # Get text from body or entire page
            body = soup.find('body')
            if body:
                text = body.get_text(separator='\n', strip=True)
            else:
                text = soup.get_text(separator='\n', strip=True)
            
            # Clean up text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            if not text or len(text) < 50:
                raise Exception("Insufficient content extracted from web page")
            
            # Create document
            document = Document(
                page_content=text,
                metadata={
                    'source': url,
                    'source_type': 'web',
                    'extraction_method': 'BeautifulSoup',
                    'content_length': len(text)
                }
            )
            
            return [document]
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error loading web page: {str(e)}")
        except Exception as e:
            raise Exception(f"Error loading web page: {str(e)}")
    
    def extract_images_from_url(self, url: str) -> List[str]:
        """
        Extract image URLs from a web page
        
        Args:
            url (str): URL of the web page
            
        Returns:
            List[str]: List of image URLs found on the page
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find all image tags
            images = soup.find_all('img')
            image_urls = []
            
            for img in images:
                img_url = img.get('src')
                if img_url:
                    # Convert relative URLs to absolute
                    if img_url.startswith('http'):
                        image_urls.append(img_url)
                    else:
                        base_url = '/'.join(url.split('/')[:3])
                        image_urls.append(base_url + img_url)
            
            return image_urls
            
        except Exception as e:
            raise Exception(f"Error extracting images from URL: {str(e)}")
    
    def validate_url(self, url: str) -> bool:
        """
        Validate if URL is accessible
        
        Args:
            url (str): URL to validate
            
        Returns:
            bool: True if URL is accessible, False otherwise
        """
        try:
            response = requests.head(url, headers=self.headers, timeout=5)
            return response.status_code == 200
        except:
            return False
