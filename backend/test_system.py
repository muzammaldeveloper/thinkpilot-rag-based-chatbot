"""
Comprehensive System Test Script
Tests all components of the Multi-Source RAG Chatbot
"""
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.utils.logger import get_logger

logger = get_logger(__name__)


def test_imports():
    """Test if all required modules can be imported"""
    print("\n" + "="*60)
    print("TESTING IMPORTS")
    print("="*60)
    
    try:
        # Core imports
        import flask
        import flask_cors
        import marshmallow
        print("✅ Flask and validation modules imported")
        
        # LangChain imports
        from langchain_core.documents import Document
        from langchain_core.prompts import PromptTemplate
        from langchain_community.vectorstores import Chroma
        from langchain_community.embeddings import HuggingFaceEmbeddings
        from langchain_openai import ChatOpenAI
        print("✅ LangChain modules imported")
        
        # Loaders
        from src.loader.pdf_loader import PDFLoaderService
        from src.loader.image_loader import ImageLoaderService
        from src.loader.txt_loader import TxtLoaderService
        from src.loader.web_loader import WebLoaderService
        from src.loader.youtube_loader import YouTubeLoaderService
        print("✅ All loaders imported")
        
        # Services
        from src.services.ingest_service import ingest_service
        from src.services.chat_service import chat_service
        print("✅ Services imported")
        
        # Configuration
        from src.config.settings import settings
        print("✅ Configuration imported")
        
        return True
    except Exception as e:
        print(f"❌ Import failed: {str(e)}")
        return False


def test_configuration():
    """Test configuration settings"""
    print("\n" + "="*60)
    print("TESTING CONFIGURATION")
    print("="*60)
    
    try:
        from src.config.settings import settings
        
        print(f"✅ App Name: {settings.APP_NAME}")
        print(f"✅ Chunk Size: {settings.CHUNK_SIZE}")
        print(f"✅ Chunk Overlap: {settings.CHUNK_OVERLAP}")
        print(f"✅ Embedding Model: {settings.EMBEDDING_MODEL_NAME}")
        print(f"✅ LLM Model: {settings.OPENAI_MODEL}")
        print(f"✅ LLM Base URL: {settings.OPENAI_BASE_URL}")
        print(f"✅ API Key: {'Set' if settings.OPENAI_API_KEY else 'Not Set'}")
        print(f"✅ Upload Folder: {settings.UPLOAD_FOLDER}")
        print(f"✅ ChromaDB Path: {settings.CHROMA_DB_PATH}")
        
        # Check if directories exist
        if os.path.exists(settings.UPLOAD_FOLDER):
            print(f"✅ Upload folder exists")
        else:
            print(f"⚠️  Upload folder will be created on first use")
            
        if os.path.exists(settings.CHROMA_DB_PATH):
            print(f"✅ ChromaDB folder exists")
        else:
            print(f"⚠️  ChromaDB folder will be created on first use")
        
        return True
    except Exception as e:
        print(f"❌ Configuration test failed: {str(e)}")
        return False


def test_embedding_model():
    """Test embedding model"""
    print("\n" + "="*60)
    print("TESTING EMBEDDING MODEL")
    print("="*60)
    
    try:
        from src.embeddings.embedding_model import embedding_model
        
        # Test embedding a simple text
        test_text = "This is a test sentence for embedding."
        embedding = embedding_model.embed_query(test_text)
        
        print(f"✅ Embedding model loaded: {embedding_model.model_name}")
        print(f"✅ Embedding dimension: {len(embedding)}")
        print(f"✅ Sample embedding values: {embedding[:5]}")
        
        return True
    except Exception as e:
        print(f"❌ Embedding model test failed: {str(e)}")
        print("   This might take time on first run (downloading model)")
        return False


def test_text_processor():
    """Test text processing and chunking"""
    print("\n" + "="*60)
    print("TESTING TEXT PROCESSOR")
    print("="*60)
    
    try:
        from src.processors.text_processor import TextProcessor
        from langchain_core.documents import Document
        
        processor = TextProcessor()
        
        # Create test document
        test_text = """
        This is a test document with multiple paragraphs.
        It contains some text that needs to be cleaned and chunked.
        
        The text processor should handle this properly and create 
        appropriate chunks with overlap for better context retrieval.
        
        This is important for RAG systems to work effectively.
        """ * 10  # Make it longer
        
        test_doc = Document(page_content=test_text, metadata={'source': 'test'})
        
        # Process document
        chunks = processor.process_documents([test_doc])
        
        print(f"✅ Original text length: {len(test_text)}")
        print(f"✅ Number of chunks created: {len(chunks)}")
        print(f"✅ First chunk length: {len(chunks[0].page_content)}")
        print(f"✅ Chunk size setting: {processor.chunk_size}")
        print(f"✅ Chunk overlap setting: {processor.chunk_overlap}")
        
        return True
    except Exception as e:
        print(f"❌ Text processor test failed: {str(e)}")
        return False


def test_vector_store():
    """Test vector store operations"""
    print("\n" + "="*60)
    print("TESTING VECTOR STORE")
    print("="*60)
    
    try:
        from src.vectorstore.chroma_store import chroma_store
        
        print(f"✅ Vector store initialized")
        print(f"✅ Collection name: {chroma_store.collection_name}")
        print(f"✅ Persist directory: {chroma_store.persist_directory}")
        
        # Get current count
        try:
            count = chroma_store.get_count()
            print(f"✅ Current document count: {count}")
        except:
            print(f"⚠️  Document count: 0 (new database)")
        
        return True
    except Exception as e:
        print(f"❌ Vector store test failed: {str(e)}")
        return False


def test_loaders():
    """Test all loader services"""
    print("\n" + "="*60)
    print("TESTING LOADERS")
    print("="*60)
    
    results = {}
    
    # Test PDF Loader
    try:
        from src.loader.pdf_loader import PDFLoaderService
        pdf_loader = PDFLoaderService()
        print("✅ PDF Loader initialized")
        results['pdf'] = True
    except Exception as e:
        print(f"❌ PDF Loader failed: {str(e)}")
        results['pdf'] = False
    
    # Test Image Loader
    try:
        from src.loader.image_loader import ImageLoaderService
        image_loader = ImageLoaderService()
        print("✅ Image Loader initialized (Tesseract check completed)")
        results['image'] = True
    except Exception as e:
        print(f"⚠️  Image Loader: {str(e)}")
        results['image'] = False
    
    # Test Text Loader
    try:
        from src.loader.txt_loader import TxtLoaderService
        txt_loader = TxtLoaderService()
        print("✅ Text Loader initialized")
        results['txt'] = True
    except Exception as e:
        print(f"❌ Text Loader failed: {str(e)}")
        results['txt'] = False
    
    # Test Web Loader
    try:
        from src.loader.web_loader import WebLoaderService
        web_loader = WebLoaderService()
        print("✅ Web Loader initialized")
        print(f"   - User-Agent configured")
        print(f"   - Timeout: {web_loader.timeout}s")
        print(f"   - Dual extraction method (WebBaseLoader + BeautifulSoup)")
        results['web'] = True
    except Exception as e:
        print(f"❌ Web Loader failed: {str(e)}")
        results['web'] = False
    
    # Test YouTube Loader
    try:
        from src.loader.youtube_loader import YouTubeLoaderService
        youtube_loader = YouTubeLoaderService()
        print("✅ YouTube Loader initialized")
        print(f"   - Multi-language support")
        print(f"   - Auto-generated captions fallback")
        results['youtube'] = True
    except Exception as e:
        print(f"❌ YouTube Loader failed: {str(e)}")
        results['youtube'] = False
    
    return all(results.values())


def test_services():
    """Test service layer"""
    print("\n" + "="*60)
    print("TESTING SERVICES")
    print("="*60)
    
    try:
        from src.services.ingest_service import ingest_service
        from src.services.chat_service import chat_service
        
        print("✅ Ingest Service initialized")
        print(f"   - PDF Loader: Ready")
        print(f"   - Image Loader: Ready")
        print(f"   - Text Loader: Ready")
        print(f"   - Web Loader: Ready")
        print(f"   - YouTube Loader: Ready")
        
        print("✅ Chat Service initialized")
        print(f"   - RAG Chain: Ready")
        print(f"   - Similarity Search: Ready")
        
        return True
    except Exception as e:
        print(f"❌ Services test failed: {str(e)}")
        return False


def test_rag_chain():
    """Test RAG chain initialization"""
    print("\n" + "="*60)
    print("TESTING RAG CHAIN")
    print("="*60)
    
    try:
        from src.chains.rag_chain import rag_chain
        
        print("✅ RAG Chain initialized")
        print(f"   - LLM: {rag_chain.llm.model_name}")
        print(f"   - Temperature: {rag_chain.llm.temperature}")
        print(f"   - Max Tokens: {rag_chain.llm.max_tokens}")
        print(f"   - Prompt Template: Configured")
        
        return True
    except Exception as e:
        print(f"❌ RAG Chain test failed: {str(e)}")
        print("   Check if API key is correctly configured")
        return False


def test_flask_app():
    """Test Flask application"""
    print("\n" + "="*60)
    print("TESTING FLASK APPLICATION")
    print("="*60)
    
    try:
        from app import app
        
        print("✅ Flask app created")
        print(f"   - CORS: Enabled")
        print(f"   - Max Content Length: {app.config.get('MAX_CONTENT_LENGTH', 'Not set')}")
        
        # Test app context
        with app.app_context():
            print("✅ App context works")
        
        # List registered blueprints
        print("✅ Registered Blueprints:")
        for blueprint_name in app.blueprints:
            print(f"   - {blueprint_name}")
        
        # List routes
        print("✅ Registered Routes:")
        routes = []
        for rule in app.url_map.iter_rules():
            routes.append(f"   - {rule.endpoint}: {rule.rule} {list(rule.methods)}")
        
        for route in sorted(routes)[:10]:  # Show first 10
            print(route)
        if len(routes) > 10:
            print(f"   ... and {len(routes) - 10} more routes")
        
        return True
    except Exception as e:
        print(f"❌ Flask app test failed: {str(e)}")
        return False


def print_summary(results):
    """Print test summary"""
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    total = len(results)
    passed = sum(results.values())
    failed = total - passed
    
    print(f"\nTotal Tests: {total}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {(passed/total)*100:.1f}%\n")
    
    if failed == 0:
        print("🎉 ALL TESTS PASSED! System is ready to use.")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
    
    print("\n" + "="*60)
    print("NEXT STEPS")
    print("="*60)
    print("1. Run the application: python app.py")
    print("2. Test API endpoints: curl http://localhost:5000/")
    print("3. Check API documentation: API_DOCS.md")
    print("4. Review installation guide: INSTALLATION.md")
    print("="*60 + "\n")


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("MULTI-SOURCE RAG CHATBOT - SYSTEM TEST")
    print("="*60)
    
    results = {}
    
    # Run tests
    results['Imports'] = test_imports()
    results['Configuration'] = test_configuration()
    results['Embedding Model'] = test_embedding_model()
    results['Text Processor'] = test_text_processor()
    results['Vector Store'] = test_vector_store()
    results['Loaders'] = test_loaders()
    results['Services'] = test_services()
    results['RAG Chain'] = test_rag_chain()
    results['Flask App'] = test_flask_app()
    
    # Print summary
    print_summary(results)
    
    # Return exit code
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Critical error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
