# 🚀 Quick Start Guide

## Prerequisites

1. **Backend Server** must be running on `http://localhost:5000`
   - See `API_DOCS.md` for backend API documentation
   - Ensure all required endpoints are available

2. **Node.js** installed on your system

## Setup Steps

### Step 1: Install Dependencies
```bash
npm install
```

### Step 2: Start Backend (Critical!)
**In a separate terminal, start your RAG Chatbot API backend**:
```bash
# Navigate to your backend directory
cd /path/to/backend

# Start the Flask server
python app.py
```

Wait for the message:
```
* Running on http://localhost:5000
```

### Step 3: Start Frontend
**In this directory**:
```bash
npm run dev
```

### Step 4: Open Browser
Open the URL shown in terminal (typically `http://localhost:5173`)

## Usage Flow

### 1. Home Page
- Click "Get Started" to begin

### 2. Ingest Tab
Upload your knowledge sources:

**Option A: Upload Files**
- Drag & drop or click to upload
- Supported: PDF, TXT, Images (JPEG, PNG, GIF, TIFF, BMP)
- Max size: 16MB per file

**Option B: Web URL**
- Enter any public webpage URL
- Click "Fetch Content"
- Content will be extracted and ingested

**Option C: YouTube**
- Enter YouTube video URL
- Click "Process Video"  
- Transcript will be extracted and ingested

### 3. Chat Tab
- Ask questions about your ingested content
- Get AI-powered answers with source citations
- View relevance scores for each source

## Example Workflow

```bash
# 1. Upload a PDF
[Ingest Tab] → Upload Files → Select document.pdf

# 2. Add a webpage
[Ingest Tab] → Web URL → https://example.com/article → Fetch Content

# 3. Add YouTube video
[Ingest Tab] → YouTube → https://youtube.com/watch?v=... → Process Video

# 4. Start chatting
Click "Start Chatting" button

# 5. Ask questions
[Chat Tab] → Type: "What is the main topic of the document?"
```

## API Configuration

**Default Backend URL**: `http://localhost:5000`

**To change**:
Edit `services/geminiService.ts`:
```typescript
const API_BASE_URL = 'http://your-url:port';
```

## Common Issues

### ❌ "Failed to fetch"
**Cause**: Backend not running  
**Fix**: Start backend on `http://localhost:5000`

### ❌ "No documents found in database"
**Cause**: No content has been ingested  
**Fix**: Go to Ingest tab and upload documents

### ❌ "File type not allowed"
**Cause**: Unsupported file format  
**Fix**: Use PDF, TXT, or supported image formats

### ❌ "File size exceeds maximum limit"
**Cause**: File larger than 16MB  
**Fix**: Compress file or split into smaller parts

## Features

✅ Multi-source ingestion (Files, Web, YouTube)  
✅ RAG-powered question answering  
✅ Source attribution with relevance scores  
✅ Dark/Light theme support  
✅ Real-time chat interface  
✅ Persistent document storage  

## Documentation

- `README.md` - Project overview
- `API_DOCS.md` - Complete API documentation
- `INTEGRATION_GUIDE.md` - Detailed integration guide
- `MIGRATION_SUMMARY.md` - Migration details from Gemini

## Support

For issues:
1. Check backend is running: `curl http://localhost:5000/health`
2. Check browser console for errors (F12)
3. Review `INTEGRATION_GUIDE.md` troubleshooting section

---

**Happy chatting!** 🎉
