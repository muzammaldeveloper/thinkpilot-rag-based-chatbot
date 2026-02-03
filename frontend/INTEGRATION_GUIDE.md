# RAG API Integration Guide

## Overview

This application has been updated to integrate with the **Multi-Source RAG Chatbot API** backend instead of using Gemini services directly. The backend handles all document processing, storage, and retrieval using a RAG (Retrieval Augmented Generation) system.

## Changes Made

### 1. Service Layer (`services/geminiService.ts`)
- **Removed**: Google Gemini AI SDK dependency
- **Added**: API integration functions for the RAG backend
- **New Functions**:
  - `uploadFile()` - Upload files to backend (PDF, TXT, Images)
  - `ingestWebUrl()` - Ingest web page content
  - `ingestYouTube()` - Ingest YouTube video transcripts
  - `askQuestion()` - Query the RAG system
  - `getIngestStats()` - Get database statistics
  - `generateRAGResponse()` - Backward compatible wrapper for chat

### 2. Ingest Page (`pages/Ingest.tsx`)
- **Updated**: File upload to use backend API
- **Updated**: Web URL ingestion to use backend API
- **Updated**: YouTube video ingestion to use backend API
- **Changed**: File type support to match backend (PDF, TXT, Images)
- **Changed**: Max file size to 16MB (backend limit)
- **Removed**: Client-side mock data and simulation messages

### 3. Chat Page (`pages/Chat.tsx`)
- **Updated**: Error handling to display backend error messages
- **Updated**: Loading message to reflect backend processing
- **Updated**: Welcome message to mention RAG database

### 4. Types (`types.ts`)
- **Added**: `docIds` field to `DocumentFile` interface to track backend document IDs

### 5. Dependencies (`package.json`)
- **Removed**: `@google/genai` package

## Backend Requirements

### Prerequisites

The application requires the **Multi-Source RAG Chatbot API** backend to be running:

**Backend Base URL**: `http://localhost:5000`

### Required Backend Endpoints

The following endpoints must be available:

#### Ingest Endpoints
- `POST /api/ingest/upload` - Upload files (PDF, TXT, Images)
- `POST /api/ingest/web` - Ingest web page content
- `POST /api/ingest/youtube` - Ingest YouTube video transcripts
- `GET /api/ingest/stats` - Get database statistics

#### Chat Endpoints
- `POST /api/chat/ask` - Ask questions using RAG
- `POST /api/chat/search` - Search for context only

#### Health Endpoints
- `GET /health` - Basic health check
- `GET /api/health/full` - Comprehensive health check

## Setup Instructions

### 1. Start the Backend

Ensure the RAG Chatbot API backend is running on `http://localhost:5000`

```bash
# In your backend directory
python app.py
```

### 2. Install Frontend Dependencies

```bash
npm install
```

### 3. Start the Frontend

```bash
npm run dev
```

### 4. Access the Application

Open your browser to the URL shown in the terminal (typically `http://localhost:5173`)

## Configuration

### Changing the Backend URL

If your backend is running on a different URL, update the `API_BASE_URL` constant in `services/geminiService.ts`:

```typescript
const API_BASE_URL = 'http://your-backend-url:port';
```

## Supported File Types

The application now supports the following file types (as per backend API):

- **Documents**: PDF (`.pdf`), Text (`.txt`)
- **Images (OCR)**: JPEG (`.jpg`, `.jpeg`), PNG (`.png`), GIF (`.gif`), TIFF (`.tiff`), BMP (`.bmp`)
- **Web**: Any public HTTP/HTTPS URL
- **YouTube**: YouTube video URLs

**Maximum File Size**: 16MB per file

## Features

### Document Ingestion
1. **File Upload**: Drag and drop or click to upload files
2. **Web Scraping**: Enter a URL to extract and ingest web content
3. **YouTube Transcripts**: Enter a YouTube URL to extract video transcripts

### Chat
1. **RAG-Powered Answers**: Get AI-generated answers based on your ingested documents
2. **Source Citations**: Answers include source references with relevance scores
3. **Context Awareness**: The backend retrieves the most relevant documents automatically

## Error Handling

The application provides user-friendly error messages for common issues:

- File upload failures
- Network connectivity issues
- Backend API errors
- Invalid URLs
- Unsupported file types

## API Response Format

### Successful Upload Response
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

### Successful Chat Response
```json
{
  "success": true,
  "question": "What is machine learning?",
  "answer": "Machine learning is...",
  "context": "Full context text",
  "sources": [
    {
      "content": "Content preview...",
      "source": "document.pdf",
      "score": 0.85
    }
  ],
  "num_sources": 3
}
```

### Error Response
```json
{
  "success": false,
  "error": "Error message here"
}
```

## Troubleshooting

### Backend Not Running
**Error**: Network request failed  
**Solution**: Ensure the backend API is running on `http://localhost:5000`

### CORS Errors
**Error**: CORS policy blocked the request  
**Solution**: Ensure the backend has CORS enabled for the frontend origin

### Upload Failures
**Error**: File size exceeds maximum limit  
**Solution**: Ensure files are under 16MB

**Error**: File type not allowed  
**Solution**: Check that the file type is supported (PDF, TXT, or Images)

### No Documents in Database
**Error**: No documents found in the database  
**Solution**: Upload documents using the Ingest tab before chatting

## Development Notes

### Service Architecture

The service layer (`services/geminiService.ts`) acts as a client for the RAG API:
- All API calls use `fetch()` with proper error handling
- Responses are typed with TypeScript interfaces
- The `generateRAGResponse()` function maintains backward compatibility with the existing chat interface

### State Management

- **Local State**: The frontend maintains a list of uploaded documents for UI display
- **Backend State**: The actual document content and vector embeddings are stored in the backend's ChromaDB
- **Document IDs**: The `docIds` field links frontend documents to backend storage

## Future Enhancements

Potential improvements:
1. Add authentication/authorization
2. Display more detailed source information from backend
3. Add document management (view, delete from backend)
4. Show real-time upload progress
5. Add pagination for large document lists
6. Implement search functionality
7. Add export/import for chat history

## License

Same as the main application.

---

**Last Updated**: February 3, 2026  
**Version**: 1.0.0
