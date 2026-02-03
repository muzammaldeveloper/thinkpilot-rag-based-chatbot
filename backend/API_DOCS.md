# 📚 Multi-Source RAG Chatbot - Complete API Documentation

> Comprehensive API reference for the Multi-Source RAG Chatbot Backend

---

## 🌐 Base Information

**Base URL:** `http://localhost:5000`  
**API Version:** `v1.0.0`  
**Content-Type:** `application/json` (except file uploads: `multipart/form-data`)

---

## 🔍 Quick Reference

| Category | Endpoint | Method | Description |
|----------|----------|--------|-------------|
| **General** | `/` | GET | API information |
| **General** | `/health` | GET | Basic health check |
| **Health** | `/api/health/full` | GET | Comprehensive system health |
| **Ingest** | `/api/ingest/upload` | POST | Upload file (PDF/Image/Text) |
| **Ingest** | `/api/ingest/web` | POST | Ingest web page |
| **Ingest** | `/api/ingest/youtube` | POST | Ingest YouTube video |
| **Ingest** | `/api/ingest/stats` | GET | Database statistics |
| **Ingest** | `/api/ingest/documents` | GET | 🆕 List all documents |
| **Ingest** | `/api/ingest/documents` | DELETE | 🆕 Delete a document |
| **Chat** | `/api/chat/ask` | POST | Ask question (RAG) - supports source filtering |
| **Chat** | `/api/chat/search` | POST | Search context only - supports source filtering |
| **Chat** | `/api/chat/health` | GET | Chat service health |

---

# 📖 Detailed API Reference

## 1️⃣ General Endpoints

### GET `/`
Home endpoint with API information.

**Request:**
```bash
curl http://localhost:5000/
```

**Response: `200 OK`**
```json
{
  "message": "Multi-Source RAG Chatbot API",
  "version": "1.0.0",
  "status": "running",
  "endpoints": {
    "ingest": {
      "upload": "/api/ingest/upload",
      "web": "/api/ingest/web",
      "youtube": "/api/ingest/youtube",
      "stats": "/api/ingest/stats"
    },
    "chat": {
      "ask": "/api/chat/ask",
      "search": "/api/chat/search",
      "health": "/api/chat/health"
    },
    "health": {
      "basic": "/health",
      "full": "/api/health/full"
    }
  }
}
```

---

### GET `/health`
Basic health check.

**Request:**
```bash
curl http://localhost:5000/health
```

**Response: `200 OK`**
```json
{
  "success": true,
  "status": "healthy",
  "message": "Application is running"
}
```

---

### GET `/api/health/full`
🆕 Comprehensive system health check for all components.

**Request:**
```bash
curl http://localhost:5000/api/health/full
```

**Response: `200 OK`** (Healthy)
```json
{
  "overall": "healthy",
  "components": {
    "flask": {
      "status": "healthy",
      "version": "OK"
    },
    "configuration": {
      "status": "healthy",
      "api_key_set": true,
      "model": "moonshotai/kimi-k2-thinking"
    },
    "embedding_model": {
      "status": "healthy",
      "model": "sentence-transformers/all-MiniLM-L6-v2"
    },
    "vector_store": {
      "status": "healthy",
      "document_count": 42,
      "collection": "rag_documents"
    },
    "loaders": {
      "status": "healthy",
      "available": ["pdf", "image", "text", "web", "youtube"]
    },
    "rag_chain": {
      "status": "healthy",
      "llm_model": "moonshotai/kimi-k2-thinking"
    },
    "services": {
      "status": "healthy",
      "available": ["ingest", "chat"]
    },
    "directories": {
      "status": "healthy",
      "directories": {
        "uploads": true,
        "chroma_db": true,
        "logs": true
      }
    }
  },
  "warnings": [],
  "errors": []
}
```

**Response: `503 Service Unavailable`** (Unhealthy)
```json
{
  "overall": "unhealthy",
  "components": {...},
  "warnings": ["Vector Store: Connection timeout"],
  "errors": ["RAG Chain: API key not configured"]
}
```

---

## 2️⃣ Ingest Endpoints

### POST `/api/ingest/upload`
Upload and process files (PDF, Image, or Text).

**Supported Formats:**
- PDF: `.pdf`
- Images: `.jpeg`, `.jpg`, `.png`, `.gif`, `.tiff`, `.bmp`
- Text: `.txt`

**Request:**
- Content-Type: `multipart/form-data`
- Body: `file` (binary file)

**Example (curl):**
```bash
curl -X POST http://localhost:5000/api/ingest/upload \
  -F "file=@document.pdf"
```

**Success Response (200):**
```json
{
  "success": true,
  "message": "File ingested successfully: document.pdf",
  "filename": "document.pdf",
  "file_type": "pdf",
  "num_chunks": 15,
  "doc_ids": ["id1", "id2", ...]
}
```

**Error Response (400):**
```json
{
  "success": false,
  "error": "File type not allowed. Allowed types: pdf, txt, jpeg, jpg, png, gif, tiff, bmp"
}
```

---

### 3. Ingest Web URL

#### POST `/api/ingest/web`

Extract and process content from a web page.

**Request:**
- Content-Type: `application/json`
- Body:
```json
{
  "url": "https://example.com"
}
```

**Example (curl):**
```bash
curl -X POST http://localhost:5000/api/ingest/web \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

**Success Response (200):**
```json
{
  "success": true,
  "message": "Web content ingested successfully",
  "url": "https://example.com",
  "num_chunks": 12,
  "doc_ids": ["id1", "id2", ...]
}
```

**Error Response (400):**
```json
{
  "success": false,
  "error": "URL is required"
}
```

---

### 4. Ingest YouTube Video

#### POST `/api/ingest/youtube`

Extract and process transcript from a YouTube video.

**Request:**
- Content-Type: `application/json`
- Body:
```json
{
  "url": "https://www.youtube.com/watch?v=VIDEO_ID"
}
```

**Example (curl):**
```bash
curl -X POST http://localhost:5000/api/ingest/youtube \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

**Success Response (200):**
```json
{
  "success": true,
  "message": "YouTube content ingested successfully",
  "url": "https://www.youtube.com/watch?v=VIDEO_ID",
  "num_chunks": 8,
  "doc_ids": ["id1", "id2", ...]
}
```

**Error Response (400):**
```json
{
  "success": false,
  "error": "Invalid YouTube URL"
}
```

---

### 5. Get Statistics

#### GET `/api/ingest/stats`

Get information about ingested documents.

**Example (curl):**
```bash
curl http://localhost:5000/api/ingest/stats
```

**Success Response (200):**
```json
{
  "success": true,
  "total_documents": 156,
  "collection_name": "rag_documents"
}
```

---

### 🆕 GET `/api/ingest/documents`
Get all unique documents/sources from the vector store.

**Request:**
```bash
curl http://localhost:5000/api/ingest/documents
```

**Success Response (200):**
```json
{
  "success": true,
  "documents": [
    {
      "source": "/uploads/research_paper.pdf",
      "source_type": "pdf",
      "chunk_count": 15,
      "doc_ids": ["id1", "id2", "..."]
    },
    {
      "source": "https://example.com/article",
      "source_type": "web",
      "chunk_count": 8,
      "doc_ids": ["id3", "id4", "..."]
    },
    {
      "source": "https://www.youtube.com/watch?v=VIDEO_ID",
      "source_type": "youtube",
      "chunk_count": 12,
      "doc_ids": ["id5", "id6", "..."]
    }
  ],
  "total_sources": 3,
  "total_chunks": 35
}
```

---

### 🆕 DELETE `/api/ingest/documents`
Delete all chunks from a specific document/source.

**Request:**
- Content-Type: `application/json`
- Body:
```json
{
  "source": "/uploads/research_paper.pdf"
}
```

**Example (curl):**
```bash
curl -X DELETE http://localhost:5000/api/ingest/documents \
  -H "Content-Type: application/json" \
  -d '{"source": "/uploads/research_paper.pdf"}'
```

**Success Response (200):**
```json
{
  "success": true,
  "deleted_count": 15,
  "source": "/uploads/research_paper.pdf",
  "message": "Successfully deleted 15 chunks"
}
```

**Error Response (400):**
```json
{
  "success": false,
  "error": "Source is required"
}
```

**Error Response (200 - No documents found):**
```json
{
  "success": true,
  "deleted_count": 0,
  "message": "No documents found for this source"
}
```

---

## 3️⃣ Chat Endpoints

### POST `/api/chat/ask`
Ask a question and get AI-generated answer using RAG (Retrieval Augmented Generation).

**Features:**
- 🤖 AI-powered answers using CanopyWave LLM
- 📚 Context retrieval from your documents
- 🔗 Source citations with relevance scores
- ✨ Comprehensive, contextual responses
- 🆕 **Source filtering** - Chat with specific documents only

**Request:**
- Content-Type: `application/json`
- Body:
```json
{
  "question": "What is machine learning?",
  "top_k": 5,  // optional, default: 5 (number of context documents)
  "sources": ["/uploads/ml_book.pdf", "https://example.com/ml"]  // 🆕 optional, filter by specific documents
}
```

**Example (curl) - All documents:**
```bash
curl -X POST http://localhost:5000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is machine learning?"}'
```

**Example (curl) - Filtered by specific documents:**
```bash
curl -X POST http://localhost:5000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is machine learning?",
    "top_k": 5,
    "sources": ["/uploads/ml_book.pdf"]
  }'
```

**Example (Python):**
```python
import requests

# Ask all documents
response = requests.post(
    "http://localhost:5000/api/chat/ask",
    json={"question": "What is machine learning?", "top_k": 5}
)

# Ask specific documents only
response = requests.post(
    "http://localhost:5000/api/chat/ask",
    json={
        "question": "What is machine learning?",
        "top_k": 5,
        "sources": ["/uploads/ml_book.pdf", "https://example.com/article"]
    }
)
print(response.json())
```

**Success Response: `200 OK`**
```json
{
  "success": true,
  "question": "What is machine learning?",
  "answer": "Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed. It involves algorithms that can identify patterns in data and make predictions or decisions based on those patterns.",
  "context": "Machine learning is a branch of AI... [full context text]",
  "sources": [
    {
      "content": "Machine learning involves training algorithms on data to recognize patterns and make predictions...",
      "source": "ml_basics.pdf",
      "score": 0.8542
    },
    {
      "content": "Supervised learning, unsupervised learning, and reinforcement learning are the three main types...",
      "source": "https://example.com/ml-guide",
      "score": 0.7891
    },
    {
      "content": "Deep learning is a subset of machine learning that uses neural networks with multiple layers...",
      "source": "deep_learning.txt",
      "score": 0.7234
    }
  ],
  "num_sources": 3,
  "filtered_sources": []  // 🆕 Empty if no filter applied, or list of sources used for filtering
}
```

**Error Response: `400 Bad Request`**
```json
{
  "success": false,
  "error": "Question is required"
}
```

**Error Response: `500 Internal Server Error`**
```json
{
  "success": false,
  "error": "No documents found in the database. Please ingest some documents first."
}
```

---

### POST `/api/chat/search`
Search for relevant context without generating an AI answer (context retrieval only).

**Use Case:** When you just need to find relevant documents without AI interpretation.

**Features:**
- 🔍 Fast similarity search
- 📊 Relevance scores for each result
- 🆕 **Source filtering** - Search within specific documents only

**Request:**
- Content-Type: `application/json`
- Body:
```json
{
  "query": "machine learning",
  "top_k": 5,  // optional, default: 5
  "sources": ["/uploads/ml_book.pdf"]  // 🆕 optional, filter by specific documents
}
```

**Example (curl) - All documents:**
```bash
curl -X POST http://localhost:5000/api/chat/search \
  -H "Content-Type: application/json" \
  -d '{"query": "neural networks"}'
```

**Example (curl) - Filtered by specific documents:**
```bash
curl -X POST http://localhost:5000/api/chat/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "neural networks",
    "top_k": 5,
    "sources": ["/uploads/ai_textbook.pdf"]
  }'
```

**Example (Python):**
```python
import requests

# Search all documents
response = requests.post(
    "http://localhost:5000/api/chat/search",
    json={"query": "neural networks", "top_k": 3}
)

# Search specific documents only
response = requests.post(
    "http://localhost:5000/api/chat/search",
    json={
        "query": "neural networks",
        "top_k": 3,
        "sources": ["/uploads/ai_textbook.pdf"]
    }
)
print(response.json())
```

**Success Response: `200 OK`**
```json
{
  "success": true,
  "query": "neural networks",
  "results": [
    {
      "content": "Neural networks are computing systems inspired by biological neural networks. They consist of layers of interconnected nodes...",
      "metadata": {
        "source": "ai_textbook.pdf",
        "page": 45,
        "source_type": "pdf"
      },
      "similarity_score": 0.8765
    },
    {
      "content": "Convolutional Neural Networks (CNNs) are specialized for processing grid-like data such as images...",
      "metadata": {
        "source": "https://example.com/deep-learning",
        "source_type": "web"
      },
      "similarity_score": 0.8234
    }
  ],
  "num_results": 2,
  "filtered_sources": []  // 🆕 Empty if no filter applied, or list of sources used for filtering
}
```

**Error Response: `400 Bad Request`**
```json
{
  "success": false,
  "error": "Query is required"
}
```

---

### GET `/api/chat/health`
Check if chat service is operational.

**Request:**
```bash
curl http://localhost:5000/api/chat/health
```

**Success Response: `200 OK`**
```json
{
  "success": true,
  "message": "Chat service is running",
  "service": "chat"
}
```

---

## 4️⃣ Error Handling

All endpoints follow consistent error response format.

### HTTP Status Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 200 | OK | Request successful |
| 400 | Bad Request | Invalid request (validation error) |
| 413 | Payload Too Large | File exceeds 16MB limit |
| 500 | Internal Server Error | Server error |
| 503 | Service Unavailable | System component unhealthy |

### Error Response Format

**Validation Error: `400 Bad Request`**
```json
{
  "success": false,
  "error": "Validation error",
  "details": {
    "field_name": ["Field is required"]
  }
}
```

**File Size Error: `413 Payload Too Large`**
```json
{
  "success": false,
  "error": "File size exceeds maximum limit of 16MB"
}
```

**Server Error: `500 Internal Server Error`**
```json
{
  "success": false,
  "error": "An internal server error occurred"
}
```

**Processing Error: `500 Internal Server Error`**
```json
{
  "success": false,
  "error": "Failed to process document: [specific error message]"
}
```

---

## 5️⃣ Usage Examples

### Complete Workflow Example

**Step 1: Upload Documents**
```bash
# Upload PDF
curl -X POST http://localhost:5000/api/ingest/upload \
  -F "file=@research_paper.pdf"

# Ingest Web Page
curl -X POST http://localhost:5000/api/ingest/web \
  -H "Content-Type: application/json" \
  -d '{"url": "https://en.wikipedia.org/wiki/Machine_learning"}'

# Ingest YouTube Video
curl -X POST http://localhost:5000/api/ingest/youtube \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=VIDEO_ID"}'
```

**Step 2: Check Stats**
```bash
curl http://localhost:5000/api/ingest/stats
```

**Step 3: Ask Questions**
```bash
curl -X POST http://localhost:5000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the main types of machine learning?"}'
```

**Step 4: Search Context**
```bash
curl -X POST http://localhost:5000/api/chat/search \
  -H "Content-Type: application/json" \
  -d '{"query": "supervised learning", "top_k": 3}'
```

### Python SDK Example

```python
import requests
from pathlib import Path

class RAGChatbot:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
    
    def upload_file(self, file_path):
        """Upload a file"""
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(
                f"{self.base_url}/api/ingest/upload",
                files=files
            )
        return response.json()
    
    def ingest_web(self, url):
        """Ingest web page"""
        response = requests.post(
            f"{self.base_url}/api/ingest/web",
            json={"url": url}
        )
        return response.json()
    
    def ingest_youtube(self, url):
        """Ingest YouTube video"""
        response = requests.post(
            f"{self.base_url}/api/ingest/youtube",
            json={"url": url}
        )
        return response.json()
    
    def get_documents(self):
        """Get all documents/sources"""
        response = requests.get(f"{self.base_url}/api/ingest/documents")
        return response.json()
    
    def delete_document(self, source):
        """Delete a document by source"""
        response = requests.delete(
            f"{self.base_url}/api/ingest/documents",
            json={"source": source}
        )
        return response.json()
    
    def ask(self, question, top_k=5, sources=None):
        """Ask a question (optionally filter by specific documents)"""
        payload = {"question": question, "top_k": top_k}
        if sources:
            payload["sources"] = sources
        response = requests.post(
            f"{self.base_url}/api/chat/ask",
            json=payload
        )
        return response.json()
    
    def search(self, query, top_k=5, sources=None):
        """Search for context (optionally filter by specific documents)"""
        payload = {"query": query, "top_k": top_k}
        if sources:
            payload["sources"] = sources
        response = requests.post(
            f"{self.base_url}/api/chat/search",
            json=payload
        )
        return response.json()
    
    def get_stats(self):
        """Get database stats"""
        response = requests.get(f"{self.base_url}/api/ingest/stats")
        return response.json()
    
    def health_check(self):
        """Check system health"""
        response = requests.get(f"{self.base_url}/api/health/full")
        return response.json()

# Usage
chatbot = RAGChatbot()

# Upload documents
chatbot.upload_file("document.pdf")
chatbot.ingest_web("https://example.com/article")
chatbot.ingest_youtube("https://www.youtube.com/watch?v=VIDEO_ID")

# List all documents
docs = chatbot.get_documents()
print(f"Total sources: {docs['total_sources']}")
for doc in docs['documents']:
    print(f"  - {doc['source']} ({doc['chunk_count']} chunks)")

# Ask questions (all documents)
result = chatbot.ask("What is the main topic?")
print(result['answer'])
print(f"Sources: {result['num_sources']}")

# Ask questions (specific documents only)
result = chatbot.ask(
    "What is machine learning?",
    sources=["document.pdf", "https://example.com/article"]
)
print(result['answer'])

# Search context (all documents)
results = chatbot.search("machine learning", top_k=3)
for r in results['results']:
    print(f"Score: {r['similarity_score']:.4f} - {r['content'][:100]}...")

# Search context (specific documents only)
results = chatbot.search(
    "neural networks",
    top_k=3,
    sources=["ai_textbook.pdf"]
)

# Delete a document
chatbot.delete_document("document.pdf")

# Check stats
stats = chatbot.get_stats()
print(f"Total documents: {stats['total_documents']}")
```

### JavaScript/Node.js Example

```javascript
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');

class RAGChatbot {
    constructor(baseURL = 'http://localhost:5000') {
        this.baseURL = baseURL;
    }

    async uploadFile(filePath) {
        const formData = new FormData();
        formData.append('file', fs.createReadStream(filePath));
        
        const response = await axios.post(
            `${this.baseURL}/api/ingest/upload`,
            formData,
            { headers: formData.getHeaders() }
        );
        return response.data;
    }

    async ingestWeb(url) {
        const response = await axios.post(
            `${this.baseURL}/api/ingest/web`,
            { url }
        );
        return response.data;
    }

    async ask(question, topK = 5) {
        const response = await axios.post(
            `${this.baseURL}/api/chat/ask`,
            { question, top_k: topK }
        );
        return response.data;
    }

    async search(query, topK = 5) {
        const response = await axios.post(
            `${this.baseURL}/api/chat/search`,
            { query, top_k: topK }
        );
        return response.data;
    }

    async getStats() {
        const response = await axios.get(
            `${this.baseURL}/api/ingest/stats`
        );
        return response.data;
    }
}

// Usage
(async () => {
    const chatbot = new RAGChatbot();
    
    // Upload and ask
    await chatbot.uploadFile('document.pdf');
    const result = await chatbot.ask('What is this document about?');
    console.log('Answer:', result.answer);
    console.log('Sources:', result.sources.length);
})();
```

---

## 6️⃣ Rate Limits & Constraints

| Constraint | Value | Description |
|------------|-------|-------------|
| **Max File Size** | 16 MB | Per upload request |
| **Supported Formats** | PDF, TXT, Images | See format details below |
| **Max Question Length** | 1000 chars | Recommended for best results |
| **Top K Range** | 1-20 | Number of context documents |
| **Chunk Size** | 500 tokens | Text splitting size |
| **Chunk Overlap** | 50 tokens | Context preservation |

### Supported File Formats

**Documents:**
- PDF (`.pdf`) - Multi-page support with page metadata
- Text (`.txt`) - UTF-8 and Latin-1 encoding

**Images (OCR):**
- JPEG (`.jpg`, `.jpeg`)
- PNG (`.png`)
- GIF (`.gif`)
- TIFF (`.tiff`)
- BMP (`.bmp`)
- *Requires Tesseract OCR installed*

**Web:**
- Any public HTTP/HTTPS URL
- Dual extraction: WebBaseLoader + BeautifulSoup fallback

**YouTube:**
- YouTube video URLs
- Multi-language transcript support
- Auto-generated captions fallback

---

## 7️⃣ Advanced Features

### 🔄 Dual-Method Web Scraping
The web loader uses two methods:
1. **Primary:** LangChain WebBaseLoader (fast, structured)
2. **Fallback:** BeautifulSoup manual scraping (robust, fallback)

Automatically switches if primary method fails.

### 🌍 Multi-Language YouTube Support
YouTube loader attempts transcripts in this order:
1. English (`en`)
2. Any available language
3. Auto-generated captions

### 🖼️ Auto-Tesseract Detection
Image loader automatically detects Tesseract OCR across platforms:
- Windows: `Program Files`, `Program Files (x86)`
- Linux: `/usr/bin`
- macOS: `/usr/local/bin`, `/opt/homebrew/bin`

Uses multiple OCR modes (PSM 6, PSM 3) for better accuracy.

### 📊 Source Citations
Every answer includes:
- Original source (file name/URL)
- Relevance score (0.0-1.0)
- Content preview (200 chars)
- Metadata (page numbers, timestamps, etc.)

---

## 8️⃣ Best Practices

### Document Ingestion

✅ **DO:**
- Upload documents in batches
- Use descriptive file names
- Verify stats after uploads
- Check health endpoint regularly

❌ **DON'T:**
- Upload duplicate documents
- Exceed 16MB file size
- Upload corrupted files

### Question Asking

✅ **DO:**
- Be specific and clear
- Use natural language
- Adjust `top_k` based on needs (3-5 recommended)
- Review source citations

❌ **DON'T:**
- Ask extremely vague questions
- Expect answers from non-ingested content
- Set `top_k` too high (>10 may reduce quality)

### Performance Tips

1. **Batch Operations:** Upload multiple files sequentially
2. **Chunk Size:** Default (500) works well; adjust for specific use cases
3. **Top K:** Start with 5, adjust based on answer quality
4. **LLM Temperature:** Default (0.7) balances creativity and accuracy

---

## 9️⃣ Troubleshooting

### Common Issues

**Issue:** `No documents found in database`
- **Solution:** Ingest documents first using upload/web/youtube endpoints

**Issue:** `File size exceeds maximum limit`
- **Solution:** Compress file or split into smaller parts (<16MB)

**Issue:** `Tesseract OCR not found`
- **Solution:** Install Tesseract from https://github.com/UB-Mannheim/tesseract/wiki

**Issue:** `No transcript available for video`
- **Solution:** Ensure YouTube video has captions enabled

**Issue:** `Web page extraction failed`
- **Solution:** Check URL accessibility; some sites block scrapers

**Issue:** `API key not configured`
- **Solution:** Set `OPENAI_API_KEY` in `.env` file

### Debug Endpoints

```bash
# Check overall health
curl http://localhost:5000/api/health/full

# Check specific service
curl http://localhost:5000/api/chat/health

# Get database stats
curl http://localhost:5000/api/ingest/stats
```

---

## 🔟 API Changelog

### v1.1.0 (Current)
- 🆕 **GET `/api/ingest/documents`** - List all documents/sources
- 🆕 **DELETE `/api/ingest/documents`** - Delete documents by source
- 🆕 **Source filtering** - Filter chat/search by specific documents
- ✅ Added `sources` parameter to `/api/chat/ask`
- ✅ Added `sources` parameter to `/api/chat/search`
- ✅ Added `filtered_sources` in responses
- ✅ Updated Python SDK with new methods

### v1.0.0
- ✅ Initial release
- ✅ File upload (PDF, Image, Text)
- ✅ Web scraping with fallback
- ✅ YouTube transcript ingestion
- ✅ RAG-based Q&A
- ✅ Context search
- ✅ Comprehensive health checks
- ✅ Multi-language support
- ✅ Auto-Tesseract detection
- ✅ Source citations with scores

---

## 📞 Support

**Documentation:**
- [README.md](README.md) - Project overview
- [INSTALLATION.md](INSTALLATION.md) - Setup guide
- [QUICKSTART.md](QUICKSTART.md) - Quick start
- [VALIDATION_CHECKLIST.md](VALIDATION_CHECKLIST.md) - Testing guide

**Logs:**
- Location: `src/logs/`
- Daily rotation
- Debug information available

**System Test:**
```bash
python test_system.py
```

---

## 📄 License & Credits

**Built with:**
- Flask (Web framework)
- LangChain (RAG framework)
- ChromaDB (Vector database)
- Sentence Transformers (Embeddings)
- CanopyWave API (LLM)
- BeautifulSoup4 (Web scraping)
- PyPDF (PDF processing)
- Pytesseract (OCR)
- YouTube Transcript API

**Version:** 1.0.0  
**Last Updated:** February 3, 2026

---

*End of API Documentation*
}
```

**File Size Error (413):**
```json
{
  "success": false,
  "error": "File size exceeds maximum limit of 16MB"
}
```

---

## Rate Limiting

Currently no rate limiting is implemented. For production, consider adding:
- Flask-Limiter
- API key authentication
- Request throttling

---

## CORS

CORS is enabled for all `/api/*` endpoints with the following configuration:
- Origins: `*` (all origins allowed)
- Methods: `GET`, `POST`, `PUT`, `DELETE`
- Headers: `Content-Type`, `Authorization`

For production, restrict origins to specific domains.
