# Multi-Source RAG Chatbot - Backend

A powerful RAG (Retrieval Augmented Generation) chatbot backend that can ingest data from multiple sources and answer questions using context-aware AI.

## 🚀 Features

### Multi-Source Data Ingestion
- **Documents**: PDF, TXT, DOCX
- **Images**: JPEG, PNG, GIF, TIFF, BMP (with OCR)
- **Web**: Extract text from any website
- **YouTube**: Extract transcripts/captions from videos

### RAG Pipeline
1. **Text Extraction**: Extract text from various sources
2. **Text Cleaning**: Clean and normalize extracted text
3. **Text Chunking**: Split text into chunks with overlapping
4. **Embeddings**: Convert text to vectors using sentence-transformers
5. **Vector Store**: Store embeddings in ChromaDB
6. **Retrieval**: Similarity search for relevant context
7. **Generation**: LLM generates answers with context

### API Endpoints

#### Ingest Endpoints
- `POST /api/ingest/upload` - Upload and ingest files
- `POST /api/ingest/web` - Ingest web page content
- `POST /api/ingest/youtube` - Ingest YouTube transcripts
- `GET /api/ingest/stats` - Get ingestion statistics

#### Chat Endpoints
- `POST /api/chat/ask` - Ask a question (RAG)
- `POST /api/chat/search` - Search for context
- `GET /api/chat/health` - Health check

## 📋 Prerequisites

- Python 3.8+
- Tesseract OCR (for image text extraction)
- OpenAI API Key (for LLM)

### Install Tesseract (Windows)
```bash
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
# Add to PATH or configure in image_loader.py
```

## 🛠️ Installation

1. **Clone the repository**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
copy .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

## 🏃 Running the Application

```bash
python app.py
```

The server will start at `http://localhost:5000`

## 📖 API Usage Examples

### 1. Upload a PDF File
```bash
curl -X POST http://localhost:5000/api/ingest/upload \
  -F "file=@document.pdf"
```

### 2. Ingest Web Content
```bash
curl -X POST http://localhost:5000/api/ingest/web \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

### 3. Ingest YouTube Video
```bash
curl -X POST http://localhost:5000/api/ingest/youtube \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=VIDEO_ID"}'
```

### 4. Ask a Question
```bash
curl -X POST http://localhost:5000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is machine learning?", "top_k": 5}'
```

### 5. Search Context
```bash
curl -X POST http://localhost:5000/api/chat/search \
  -H "Content-Type: application/json" \
  -d '{"query": "machine learning", "top_k": 5}'
```

## 🏗️ Project Structure

```
backend/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── src/
│   ├── __init__.py
│   ├── chains/
│   │   └── rag_chain.py       # RAG chain with LLM
│   ├── config/
│   │   └── settings.py        # Configuration settings
│   ├── embeddings/
│   │   └── embedding_model.py # Sentence transformers
│   ├── loader/
│   │   ├── pdf_loader.py      # PDF loader
│   │   ├── image_loader.py    # Image OCR loader
│   │   ├── txt_loader.py      # Text file loader
│   │   ├── web_loader.py      # Web scraper
│   │   └── youtube_loader.py  # YouTube transcript loader
│   ├── processors/
│   │   └── text_processor.py  # Text cleaning & chunking
│   ├── retriever/
│   │   └── similarity_search.py # Vector similarity search
│   ├── routes/
│   │   ├── ingest_routes.py   # Ingestion API routes
│   │   └── chat_routes.py     # Chat API routes
│   ├── services/
│   │   ├── ingest_service.py  # Ingestion business logic
│   │   └── chat_service.py    # Chat business logic
│   ├── utils/
│   │   └── helpers.py         # Helper utilities
│   ├── vectorstore/
│   │   └── chroma_store.py    # ChromaDB vector store
│   ├── chroma_db/             # ChromaDB storage (auto-created)
│   └── uploads/               # Uploaded files (auto-created)
```

## ⚙️ Configuration

Edit `src/config/settings.py` to customize:

- **Chunk Size**: Default 500 characters
- **Chunk Overlap**: Default 50 characters
- **Embedding Model**: sentence-transformers/all-MiniLM-L6-v2
- **Similarity Top K**: Default 5 documents
- **LLM Settings**: Model, temperature, max tokens

## 🔒 Error Handling

The system includes comprehensive error handling:
- **Marshmallow validation** for input validation
- **Try-catch blocks** to prevent crashes
- **Graceful error messages** in JSON responses
- **Logging** for debugging

## 🧪 Testing

Test the API using the home endpoint:
```bash
curl http://localhost:5000/
```

## 📝 Notes

- First run will download the embedding model (~90MB)
- ChromaDB creates a persistent database in `chroma_db/`
- Uploaded files are stored in `uploads/`
- System prompts can be customized in `settings.py`

## 🤝 Contributing

This is a complete RAG chatbot system with:
✅ Multi-source data ingestion
✅ Text processing & chunking
✅ Vector embeddings & storage
✅ Similarity search & retrieval
✅ LLM integration
✅ Error handling & validation
✅ Clean code with comments
✅ RESTful API design

## 📄 License

MIT License
