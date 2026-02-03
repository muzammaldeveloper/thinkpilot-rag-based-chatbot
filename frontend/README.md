<div align="center">
<img width="1200" height="475" alt="GHBanner" src="https://github.com/user-attachments/assets/0aa67016-6eaf-458a-adb2-6e31a0763ed6" />
</div>

# Multi-Source RAG Chatbot

A powerful Retrieval-Augmented Generation (RAG) chatbot that allows you to upload documents, ingest web content, and have intelligent conversations with your data.

## 🎯 Features

### Core Capabilities
- 📄 **Multi-Source Ingestion**: Upload PDFs, text files, images, web URLs, and YouTube videos
- 💬 **Intelligent Chat**: Ask questions and get answers backed by your documents
- 🔍 **Source Attribution**: See exactly which documents were used to answer your questions
- 📊 **Relevance Scoring**: Visual indicators show how relevant each source is
- 🎨 **Modern UI**: Beautiful dark mode support and responsive design

### Document Management (NEW! 🎉)
- 📋 **View All Documents**: See all documents in your vector database
- 🗑️ **Delete Documents**: Remove outdated or incorrect documents
- 🎯 **Filter by Documents**: Query only specific documents for targeted answers
- 📊 **Chunk Statistics**: See how many chunks each document was split into

### Content Sources Supported
- **Files**: PDF, TXT, Images (JPEG, PNG, GIF, TIFF, BMP) - up to 16MB
- **Web Pages**: Any publicly accessible URL
- **YouTube Videos**: Automatic transcript extraction and processing

## 🚀 Quick Start

### Prerequisites
- Node.js (v16 or higher)
- Python backend server running on `http://localhost:5000`
- Backend must have the RAG Chatbot API (see [API_DOCS.md](API_DOCS.md))

### Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Run the development server:**
   ```bash
   npm run dev
   ```

3. **Open your browser:**
   Navigate to `http://localhost:5173` (or the port shown in terminal)

## 📖 Usage Guide

### 1. Upload Documents (Ingest Page)

**Manage Existing Documents:**
- View all documents in the Document Management section
- See chunk counts and source types
- Delete documents by clicking the trash icon

**Add New Documents:**
- **Upload Files**: Drag & drop or click to select files
- **Ingest Web Content**: Paste a URL and click "Fetch Content"
- **YouTube Videos**: Paste video URL to extract transcript

### 2. Chat with Your Data (Chat Page)

**Basic Chat:**
1. Upload documents first (or use existing ones)
2. Type your question in the chat input
3. Get answers with source attribution and relevance scores

**Filter by Documents (NEW!):**
1. Click "Filter by Documents" to expand the selector
2. Check the boxes for documents you want to query
3. Ask your question - it will only use selected documents
4. Clear selection to query all documents

**View Sources:**
- Click the arrow next to "Sources" to expand
- See which documents were used
- View relevance scores (0-100%)
- Read content previews

### 3. Clear Chat History
- Click the trash icon to clear all messages and start fresh

## 🎨 Features in Detail

### Collapsible Sources
Each AI response includes a collapsible sources section showing:
- Source document name
- Relevance score with visual progress bar
- Content preview (expandable)
- Source number for easy reference

### Document Filtering
Perfect for:
- **Comparing sources**: Select multiple documents to compare information
- **Single document queries**: Focus on one specific document
- **Excluding irrelevant docs**: Temporarily filter out unrelated documents
- **Targeted research**: Query specific subsets of your knowledge base

### Document Management
Keep your vector database clean:
- **View**: See all ingested documents at a glance
- **Monitor**: Check chunk counts to understand document size
- **Delete**: Remove outdated or incorrect documents
- **Organize**: Maintain a clean knowledge base

## 🛠️ Technical Stack

- **Frontend**: React 19, TypeScript, Vite, TailwindCSS
- **Backend**: Flask-based RAG API with LangChain & ChromaDB
- **UI Components**: Custom components with dark mode
- **State Management**: React hooks (useState, useEffect)
- **HTTP Client**: Native Fetch API

## 📁 Project Structure

```
thinkpilot/
├── components/          # React components
│   ├── ChatMessage.tsx     # Chat message display with sources
│   ├── DocumentManager.tsx # Document management UI
│   ├── DocumentSelector.tsx # Document filtering UI
│   ├── Icons.tsx           # Icon components
│   ├── Layout.tsx          # Main layout
│   ├── Shared.tsx          # Shared UI components
│   └── Sidebar.tsx         # Navigation sidebar
├── pages/              # Page components
│   ├── Chat.tsx           # Chat interface
│   ├── Home.tsx           # Landing page
│   └── Ingest.tsx         # Document upload/ingest
├── services/           # API services
│   └── geminiService.ts   # Backend API integration
├── context/            # React context
│   └── ThemeContext.tsx   # Dark mode management
├── types.ts            # TypeScript type definitions
├── App.tsx             # Main app component
├── API_DOCS.md         # Backend API documentation
├── DOCUMENT_MANAGEMENT_GUIDE.md  # Document management docs
└── FEATURE_SUMMARY.md  # New features summary
```

## 🔧 Configuration

The app connects to a backend API at `http://localhost:5000`. 

**Backend Requirements:**
- GET `/api/ingest/documents` - List all documents
- DELETE `/api/ingest/documents` - Delete document
- POST `/api/ingest/file` - Upload files
- POST `/api/ingest/web` - Ingest web URLs
- POST `/api/ingest/youtube` - Ingest YouTube videos
- POST `/api/chat/ask` - Ask questions (with optional source filtering)
- POST `/api/chat/search` - Semantic search (with optional source filtering)
- GET `/api/stats` - Get database statistics

See [API_DOCS.md](API_DOCS.md) for complete API documentation.

## 📚 Documentation

- **[API_DOCS.md](API_DOCS.md)** - Complete backend API reference
- **[DOCUMENT_MANAGEMENT_GUIDE.md](DOCUMENT_MANAGEMENT_GUIDE.md)** - Document management features
- **[FEATURE_SUMMARY.md](FEATURE_SUMMARY.md)** - Quick feature overview
- **[INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)** - Integration guide
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Common issues and solutions

## 🐛 Troubleshooting

### Backend Connection Issues
- Ensure backend is running on `http://localhost:5000`
- Check browser console for CORS errors
- Verify backend API endpoints are accessible

### Upload Failures
- Check file size (max 16MB)
- Verify file type is supported
- Ensure backend has write permissions
- Check backend logs for errors

### Document Filtering Not Working
- Verify documents are selected (highlighted)
- Check network tab for `sources` parameter
- Ensure selected documents exist in database

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for more details.

## 🎯 Use Cases

1. **Research**: Upload academic papers and ask comparative questions
2. **Documentation**: Ingest product manuals and get instant answers
3. **Content Analysis**: Upload articles/blogs and extract insights
4. **Meeting Notes**: Process transcripts and find key decisions
5. **Learning**: Upload textbooks and ask study questions
6. **Code Review**: Upload code files and ask about implementation

## 🔒 Privacy & Security

- All documents are processed locally on your backend
- No data sent to third-party services (except LLM API if configured)
- Vector database stored locally
- Full control over document deletion

## 🚀 Future Enhancements

Potential features:
- [ ] Bulk document operations
- [ ] Document preview/inspection
- [ ] Metadata editing (rename, tag)
- [ ] Usage statistics per document
- [ ] Export/import collections
- [ ] Document versioning
- [ ] Advanced search filters

## 📄 License

[Your License Here]

## 🤝 Contributing

Contributions welcome! Please open an issue or submit a pull request.

## 📞 Support

For issues or questions:
1. Check documentation files
2. Review browser console for errors
3. Verify backend is running
4. Check backend logs

---

**Built with ❤️ using React, TypeScript, and RAG technology**
