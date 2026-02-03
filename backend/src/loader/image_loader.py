"""
Image Loader - Extract text from images using OCR
Supports: JPEG, GIF, PNG, TIFF, BMP, WebP
Enhanced with multi-language support and advanced OCR configurations
Production-ready with LangChain integration
"""
from typing import List, Optional
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
from langchain_core.documents import Document
import os
import re

# Try to import LangChain's UnstructuredImageLoader (optional but recommended for production)
try:
    from langchain_community.document_loaders import UnstructuredImageLoader
    LANGCHAIN_LOADER_AVAILABLE = True
except ImportError:
    LANGCHAIN_LOADER_AVAILABLE = False
    print("INFO: UnstructuredImageLoader not available. Using pytesseract only.")


class ImageLoaderService:
    """Service to extract text from images using OCR with advanced features"""
    
    def __init__(self, languages: str = 'eng+urd+ara', use_langchain: bool = True):
        """
        Initialize Image Loader Service
        
        Args:
            languages (str): Languages for OCR (eng=English, urd=Urdu, ara=Arabic)
            use_langchain (bool): Use LangChain UnstructuredImageLoader if available (default: True)
        """
        self.languages = languages
        self.use_langchain = use_langchain and LANGCHAIN_LOADER_AVAILABLE
        
        # Try to configure Tesseract path automatically
        self._configure_tesseract()
    
    def _configure_tesseract(self):
        """Auto-configure Tesseract OCR path"""
        import platform
        
        # Common Tesseract installation paths
        tesseract_paths = []
        
        if platform.system() == 'Windows':
            tesseract_paths = [
                r'C:\Program Files\Tesseract-OCR\tesseract.exe',
                r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
                r'C:\Users\{}\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'.format(os.getenv('USERNAME', '')),
            ]
        elif platform.system() == 'Linux':
            tesseract_paths = ['/usr/bin/tesseract', '/usr/local/bin/tesseract']
        elif platform.system() == 'Darwin':  # macOS
            tesseract_paths = ['/usr/local/bin/tesseract', '/opt/homebrew/bin/tesseract']
        
        # Try to find Tesseract
        for path in tesseract_paths:
            if os.path.exists(path):
                pytesseract.pytesseract.tesseract_cmd = path
                return
        
        # If not found, try default (might be in PATH)
        try:
            pytesseract.get_tesseract_version()
        except:
            print("WARNING: Tesseract OCR not found. Image text extraction may not work.")
            print("Please install Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")
    
    def _preprocess_image(self, image: Image.Image) -> Image.Image:
        """
        Preprocess image for better OCR accuracy
        
        Args:
            image (Image.Image): Input image
            
        Returns:
            Image.Image: Preprocessed image
        """
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Convert to grayscale
        image = image.convert('L')
        
        # Enhance contrast
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2.0)
        
        # Enhance sharpness
        enhancer = ImageEnhance.Sharpness(image)
        image = enhancer.enhance(1.5)
        
        # Apply filter to reduce noise
        image = image.filter(ImageFilter.MedianFilter(size=3))
        
        return image
    
    def _clean_text(self, text: str) -> str:
        """
        Clean extracted text
        
        Args:
            text (str): Raw text from OCR
            
        Returns:
            str: Cleaned text
        """
        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)
        
        # Remove multiple newlines
        text = re.sub(r'\n\s*\n', '\n\n', text)
        
        # Strip leading/trailing whitespace
        text = text.strip()
        
        return text
    
    def _load_with_langchain(self, file_path: str) -> List[Document]:
        """
        Load image using LangChain's UnstructuredImageLoader (production method)
        
        Args:
            file_path (str): Path to the image file
            
        Returns:
            List[Document]: Documents with extracted text
        """
        try:
            loader = UnstructuredImageLoader(file_path, mode="elements")
            documents = loader.load()
            
            # Enhance metadata
            for doc in documents:
                doc.metadata['source'] = file_path
                doc.metadata['source_type'] = 'image'
                doc.metadata['file_name'] = os.path.basename(file_path)
                doc.metadata['loader_type'] = 'langchain_unstructured'
                doc.metadata['word_count'] = len(doc.page_content.split())
                doc.metadata['text_length'] = len(doc.page_content)
            
            return documents
        except Exception as e:
            raise Exception(f"LangChain image loading failed: {str(e)}")
    
    def load_image(self, file_path: str, preprocess: bool = True, languages: Optional[str] = None) -> List[Document]:
        """
        Extract text from an image file using OCR with advanced options
        
        Args:
            file_path (str): Path to the image file
            preprocess (bool): Whether to preprocess image for better OCR (default: True)
            languages (str): Override default languages for this image
            
        Returns:
            List[Document]: List containing Document with extracted text
        """
        # Try LangChain method first (production-ready)
        if self.use_langchain:
            try:
                return self._load_with_langchain(file_path)
            except Exception as e:
                print(f"INFO: LangChain loader failed, falling back to pytesseract: {str(e)}")
        
        # Fallback to pytesseract method
        try:
            # Open image
            image = Image.open(file_path)
            original_size = image.size
            original_mode = image.mode
            original_format = image.format
            
            # Use specified languages or default
            ocr_languages = languages or self.languages
            
            # Store original for comparison
            original_image = image.copy()
            
            # Preprocess if enabled
            if preprocess:
                image = self._preprocess_image(image)
            else:
                # Convert to RGB if necessary
                if image.mode != 'RGB':
                    image = image.convert('RGB')
            
            # Try multiple OCR configurations for best results
            ocr_configs = [
                r'--oem 3 --psm 6',  # Assume uniform block of text
                r'--oem 3 --psm 3',  # Fully automatic page segmentation
                r'--oem 3 --psm 4',  # Assume single column of text
                r'--oem 3 --psm 11', # Sparse text
            ]
            
            best_text = ""
            best_confidence = 0
            
            for config in ocr_configs:
                try:
                    # Extract text with current config
                    text = pytesseract.image_to_string(
                        image, 
                        config=config, 
                        lang=ocr_languages
                    )
                    
                    # Clean text
                    text = self._clean_text(text)
                    
                    # Get OCR confidence data
                    data = pytesseract.image_to_data(
                        image, 
                        config=config, 
                        lang=ocr_languages,
                        output_type=pytesseract.Output.DICT
                    )
                    
                    # Calculate average confidence
                    confidences = [int(conf) for conf in data['conf'] if conf != '-1']
                    avg_confidence = sum(confidences) / len(confidences) if confidences else 0
                    
                    # Keep best result
                    if len(text) > len(best_text) and avg_confidence > best_confidence:
                        best_text = text
                        best_confidence = avg_confidence
                        
                except Exception as e:
                    continue
            
            # Use best text found
            text = best_text
            
            # If still no text, try with original image (no preprocessing)
            if (not text or len(text) < 3) and preprocess:
                text = pytesseract.image_to_string(
                    original_image.convert('RGB'),
                    config=r'--oem 3 --psm 3',
                    lang=ocr_languages
                )
                text = self._clean_text(text)
            
            if not text or len(text) < 3:
                raise Exception("No meaningful text could be extracted from the image. The image may not contain readable text.")
            
            # Create document with comprehensive metadata
            document = Document(
                page_content=text,
                metadata={
                    'source': file_path,
                    'source_type': 'image',
                    'loader_type': 'pytesseract',
                    'image_format': original_format,
                    'image_size': original_size,
                    'image_mode': original_mode,
                    'text_length': len(text),
                    'word_count': len(text.split()),
                    'ocr_confidence': round(best_confidence, 2),
                    'languages': ocr_languages,
                    'preprocessing_applied': preprocess,
                    'file_name': os.path.basename(file_path)
                }
            )
            
            return [document]
            
        except pytesseract.TesseractNotFoundError:
            raise Exception(
                "Tesseract OCR is not installed or not found in PATH. "
                "Please install Tesseract from: https://github.com/UB-Mannheim/tesseract/wiki"
            )
        except Exception as e:
            raise Exception(f"Error extracting text from image: {str(e)}")
    
    def validate_image(self, file_path: str) -> bool:
        """
        Validate if file is a valid image
        
        Args:
            file_path (str): Path to the image file
            
        Returns:
            bool: True if valid image, False otherwise
        """
        try:
            img = Image.open(file_path)
            img.verify()
            return True
        except:
            return False
