# 🎨 Frontend API Documentation
## Multi-Source RAG Chatbot - Backend Integration Guide

> **Quick Reference Guide for Frontend Developers**  
> Complete API documentation with TypeScript examples and React integration patterns

---

## 📋 Table of Contents
1. [Quick Start](#quick-start)
2. [API Endpoints Overview](#api-endpoints-overview)
3. [TypeScript Type Definitions](#typescript-type-definitions)
4. [API Service Layer](#api-service-layer)
5. [React Hooks & Components](#react-hooks--components)
6. [Error Handling](#error-handling)
7. [Testing with cURL](#testing-with-curl)

---

## 🚀 Quick Start

### Base Configuration
```typescript
// src/config/api.ts
export const API_CONFIG = {
  BASE_URL: 'http://localhost:5000',
  TIMEOUT: 30000,
  HEADERS: {
    'Content-Type': 'application/json',
  }
};
```

### Axios Setup
```typescript
// src/services/api.ts
import axios from 'axios';
import { API_CONFIG } from '../config/api';

export const api = axios.create({
  baseURL: API_CONFIG.BASE_URL,
  timeout: API_CONFIG.TIMEOUT,
  headers: API_CONFIG.HEADERS,
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    console.log(`🚀 ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('❌ API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);
```

---

## 📚 API Endpoints Overview

### Summary Table

| Category | Endpoint | Method | Description |
|----------|----------|--------|-------------|
| **General** | `/` | GET | API information |
| **Health** | `/health` | GET | Basic health check |
| **Health** | `/api/health/full` | GET | Comprehensive system health |
| **Ingest** | `/api/ingest/upload` | POST | Upload files (PDF/Image/TXT) |
| **Ingest** | `/api/ingest/web` | POST | Ingest web page content |
| **Ingest** | `/api/ingest/youtube` | POST | Ingest YouTube transcripts |
| **Ingest** | `/api/ingest/stats` | GET | Database statistics |
| **Ingest** | `/api/ingest/documents` | GET | **NEW:** List all documents |
| **Ingest** | `/api/ingest/documents` | DELETE | **NEW:** Delete a document |
| **Chat** | `/api/chat/ask` | POST | Ask question with RAG (supports source filtering) |
| **Chat** | `/api/chat/search` | POST | Search context only (supports source filtering) |
| **Chat** | `/api/chat/health` | GET | Chat service health |

---

## 🔷 TypeScript Type Definitions

```typescript
// src/types/api.ts

// ============= Response Types =============

export interface ApiResponse {
  message: string;
  version: string;
  status: string;
  endpoints: {
    ingest: string[];
    chat: string[];
    health: string[];
  };
}

export interface HealthResponse {
  status: string;
  timestamp: string;
  uptime: number;
}

export interface FullHealthResponse {
  overall: string;
  components: {
    flask: { status: string };
    config: { status: string; model: string };
    embeddings: { status: string; model: string; dimension: number };
    vectorstore: { status: string; documents: number };
    loaders: { status: string; available: string[] };
    rag_chain: { status: string };
  };
  warnings: string[];
  errors: string[];
}

export interface Source {
  content: string;
  metadata: {
    source: string;
    source_type: string;
    page?: number;
    chunk_index?: number;
  };
  score?: number;
}

// NEW: Document in the vector store
export interface DocumentInfo {
  source: string;
  source_type: string;
  chunk_count: number;
  doc_ids: string[];
}

// NEW: Get all documents response
export interface DocumentsResponse {
  success: boolean;
  documents: DocumentInfo[];
  total_sources: number;
  total_chunks: number;
}

// NEW: Delete document response
export interface DeleteDocumentResponse {
  success: boolean;
  deleted_count: number;
  source: string;
  message: string;
}

export interface UploadResponse {
  success: boolean;
  message: string;
  filename: string;
  file_type: string;
  num_chunks: number;
  processing_time: number;
}

export interface WebIngestResponse {
  success: boolean;
  message: string;
  url: string;
  num_chunks: number;
  processing_time: number;
}

export interface YoutubeIngestResponse {
  success: boolean;
  message: string;
  video_id: string;
  video_title?: string;
  num_chunks: number;
  processing_time: number;
}

export interface StatsResponse {
  success: boolean;
  total_documents: number;
  collection_name: string;
  vector_store: string;
}

export interface ChatResponse {
  success: boolean;
  question: string;
  answer: string;
  sources: Source[];
  num_sources: number;
  processing_time: number;
  filtered_sources: string[];  // NEW: List of sources used for filtering
}

export interface SearchResponse {
  success: boolean;
  query: string;
  results: Source[];
  num_results: number;
  filtered_sources: string[];  // NEW: List of sources used for filtering
}

export interface ErrorResponse {
  success: false;
  error: string;
  details?: string;
}

// ============= Request Types =============

export interface ChatRequest {
  question: string;
  top_k?: number;
  sources?: string[];  // NEW: Optional filter by specific documents
}

export interface SearchRequest {
  query: string;
  top_k?: number;
  sources?: string[];  // NEW: Optional filter by specific documents
}

export interface DeleteDocumentRequest {
  source: string;  // The source path/URL to delete
}

export interface WebIngestRequest {
  url: string;
}

export interface YoutubeIngestRequest {
  url: string;
}
```

---

## 🛠️ API Service Layer

### Complete Service Implementation

```typescript
// src/services/apiService.ts
import { api } from './api';
import {
  ApiResponse,
  HealthResponse,
  FullHealthResponse,
  UploadResponse,
  WebIngestResponse,
  YoutubeIngestResponse,
  StatsResponse,
  ChatResponse,
  SearchResponse,
  ChatRequest,
  SearchRequest,
  WebIngestRequest,
  YoutubeIngestRequest,
} from '../types/api';

// ============= General Services =============

export const generalService = {
  /**
   * Get API information
   */
  getInfo: async (): Promise<ApiResponse> => {
    const { data } = await api.get('/');
    return data;
  },

  /**
   * Basic health check
   */
  healthCheck: async (): Promise<HealthResponse> => {
    const { data } = await api.get('/health');
    return data;
  },

  /**
   * Comprehensive system health check
   */
  fullHealthCheck: async (): Promise<FullHealthResponse> => {
    const { data } = await api.get('/api/health/full');
    return data;
  },
};

// ============= Ingest Services =============

export const ingestService = {
  /**
   * Upload and ingest a file (PDF, Image, TXT)
   * @param file - File to upload
   */
  uploadFile: async (file: File): Promise<UploadResponse> => {
    const formData = new FormData();
    formData.append('file', file);

    const { data } = await api.post('/api/ingest/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      timeout: 60000, // 60 seconds for large files
    });
    return data;
  },

  /**
   * Ingest content from a web page
   * @param url - Web page URL
   */
  ingestWeb: async (url: string): Promise<WebIngestResponse> => {
    const payload: WebIngestRequest = { url };
    const { data } = await api.post('/api/ingest/web', payload);
    return data;
  },

  /**
   * Ingest transcript from a YouTube video
   * @param url - YouTube video URL
   */
  ingestYoutube: async (url: string): Promise<YoutubeIngestResponse> => {
    const payload: YoutubeIngestRequest = { url };
    const { data } = await api.post('/api/ingest/youtube', payload);
    return data;
  },

  /**
   * Get database statistics
   */
  getStats: async (): Promise<StatsResponse> => {
    const { data } = await api.get('/api/ingest/stats');
    return data;
  },

  /**
   * Get all documents/sources from the vector store
   */
  getDocuments: async (): Promise<DocumentsResponse> => {
    const { data } = await api.get('/api/ingest/documents');
    return data;
  },

  /**
   * Delete a document by source
   * @param source - The source path/URL to delete
   */
  deleteDocument: async (source: string): Promise<DeleteDocumentResponse> => {
    const { data } = await api.delete('/api/ingest/documents', {
      data: { source },
    });
    return data;
  },
};

// ============= Chat Services =============

export const chatService = {
  /**
   * Ask a question using RAG
   * @param question - User's question
   * @param top_k - Number of context documents to use (default: 5)
   * @param sources - Optional list of sources to filter by
   */
  ask: async (question: string, top_k: number = 5, sources?: string[]): Promise<ChatResponse> => {
    const payload: ChatRequest = { question, top_k, sources };
    const { data } = await api.post('/api/chat/ask', payload);
    return data;
  },

  /**
   * Search for context without generating answer
   * @param query - Search query
   * @param top_k - Number of results to return (default: 5)
   * @param sources - Optional list of sources to filter by
   */
  search: async (query: string, top_k: number = 5, sources?: string[]): Promise<SearchResponse> => {
    const payload: SearchRequest = { query, top_k, sources };
    const { data } = await api.post('/api/chat/search', payload);
    return data;
  },

  /**
   * Chat service health check
   */
  healthCheck: async (): Promise<HealthResponse> => {
    const { data } = await api.get('/api/chat/health');
    return data;
  },
};
```

---

## ⚛️ React Hooks & Components

### Custom Hooks

```typescript
// src/hooks/useUpload.ts
import { useMutation } from '@tanstack/react-query';
import { ingestService } from '../services/apiService';
import { toast } from 'react-hot-toast';

export const useUpload = () => {
  return useMutation({
    mutationFn: ingestService.uploadFile,
    onSuccess: (data) => {
      toast.success(`✅ Uploaded: ${data.num_chunks} chunks created`);
    },
    onError: (error: any) => {
      toast.error(`❌ Upload failed: ${error.response?.data?.error || error.message}`);
    },
  });
};

// src/hooks/useWebIngest.ts
import { useMutation } from '@tanstack/react-query';
import { ingestService } from '../services/apiService';
import { toast } from 'react-hot-toast';

export const useWebIngest = () => {
  return useMutation({
    mutationFn: ingestService.ingestWeb,
    onSuccess: (data) => {
      toast.success(`✅ Web page ingested: ${data.num_chunks} chunks`);
    },
    onError: (error: any) => {
      toast.error(`❌ Web ingest failed: ${error.response?.data?.error || error.message}`);
    },
  });
};

// src/hooks/useYoutubeIngest.ts
import { useMutation } from '@tanstack/react-query';
import { ingestService } from '../services/apiService';
import { toast } from 'react-hot-toast';

export const useYoutubeIngest = () => {
  return useMutation({
    mutationFn: ingestService.ingestYoutube,
    onSuccess: (data) => {
      toast.success(`✅ YouTube ingested: ${data.video_title || data.video_id}`);
    },
    onError: (error: any) => {
      toast.error(`❌ YouTube ingest failed: ${error.response?.data?.error || error.message}`);
    },
  });
};

// src/hooks/useChat.ts
import { useMutation } from '@tanstack/react-query';
import { chatService } from '../services/apiService';

export const useChat = () => {
  return useMutation({
    mutationFn: ({ question, top_k, sources }: { question: string; top_k?: number; sources?: string[] }) =>
      chatService.ask(question, top_k, sources),
  });
};

// src/hooks/useStats.ts
import { useQuery } from '@tanstack/react-query';
import { ingestService } from '../services/apiService';

export const useStats = () => {
  return useQuery({
    queryKey: ['stats'],
    queryFn: ingestService.getStats,
    refetchInterval: 30000, // Refetch every 30 seconds
  });
};
```

### Example Components

```typescript
// src/components/FileUploader.tsx
import React, { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { useUpload } from '../hooks/useUpload';

export const FileUploader: React.FC = () => {
  const { mutate: uploadFile, isPending } = useUpload();

  const onDrop = useCallback((acceptedFiles: File[]) => {
    if (acceptedFiles.length > 0) {
      uploadFile(acceptedFiles[0]);
    }
  }, [uploadFile]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'text/plain': ['.txt'],
      'image/*': ['.jpg', '.jpeg', '.png', '.gif', '.tiff', '.bmp'],
    },
    maxSize: 16 * 1024 * 1024, // 16MB
    multiple: false,
  });

  return (
    <div
      {...getRootProps()}
      className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
        isDragActive ? 'border-blue-500 bg-blue-50' : 'border-gray-300 hover:border-gray-400'
      }`}
    >
      <input {...getInputProps()} />
      {isPending ? (
        <p className="text-gray-600">Uploading...</p>
      ) : isDragActive ? (
        <p className="text-blue-600">Drop the file here...</p>
      ) : (
        <div>
          <p className="text-gray-600">Drag & drop a file here, or click to select</p>
          <p className="text-sm text-gray-400 mt-2">
            Supported: PDF, TXT, Images (max 16MB)
          </p>
        </div>
      )}
    </div>
  );
};

// src/components/ChatBox.tsx
import React, { useState } from 'react';
import { useChat } from '../hooks/useChat';
import { ChatResponse } from '../types/api';

export const ChatBox: React.FC = () => {
  const [question, setQuestion] = useState('');
  const [history, setHistory] = useState<ChatResponse[]>([]);
  const { mutate: ask, isPending } = useChat();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!question.trim()) return;

    ask(
      { question },
      {
        onSuccess: (data) => {
          setHistory((prev) => [...prev, data]);
          setQuestion('');
        },
      }
    );
  };

  return (
    <div className="flex flex-col h-full">
      {/* Chat History */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {history.map((chat, index) => (
          <div key={index} className="space-y-2">
            {/* Question Bubble */}
            <div className="bg-blue-100 p-3 rounded-lg max-w-4xl">
              <p className="font-semibold text-blue-900 whitespace-pre-wrap break-words">
                Q: {chat.question}
              </p>
            </div>
            
            {/* Answer Bubble */}
            <div className="bg-gray-100 p-3 rounded-lg max-w-4xl">
              <p className="text-gray-800 whitespace-pre-wrap break-words leading-relaxed">
                A: {chat.answer}
              </p>
              <div className="mt-2 text-xs text-gray-500">
                {chat.num_sources} sources • {chat.processing_time.toFixed(2)}s
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Input Form */}
      <form onSubmit={handleSubmit} className="border-t p-4">
        <div className="flex gap-2">
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask a question..."
            className="flex-1 px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            disabled={isPending}
          />
          <button
            type="submit"
            disabled={isPending || !question.trim()}
            className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 transition-colors"
          >
            {isPending ? 'Asking...' : 'Ask'}
          </button>
        </div>
      </form>
    </div>
  );
};

// src/components/WebIngestForm.tsx
import React, { useState } from 'react';
import { useWebIngest } from '../hooks/useWebIngest';

export const WebIngestForm: React.FC = () => {
  const [url, setUrl] = useState('');
  const { mutate: ingestWeb, isPending } = useWebIngest();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!url.trim()) return;
    ingestWeb(url, {
      onSuccess: () => setUrl(''),
    });
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Web Page URL
        </label>
        <input
          type="url"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          placeholder="https://example.com/article"
          className="w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          disabled={isPending}
        />
      </div>
      <button
        type="submit"
        disabled={isPending || !url.trim()}
        className="w-full px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50"
      >
        {isPending ? 'Ingesting...' : 'Ingest Web Page'}
      </button>
    </form>
  );
};

// src/components/StatsCard.tsx
import React from 'react';
import { useStats } from '../hooks/useStats';

export const StatsCard: React.FC = () => {
  const { data, isLoading, error } = useStats();

  if (isLoading) return <div>Loading stats...</div>;
  if (error) return <div>Error loading stats</div>;
  if (!data) return null;

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h3 className="text-lg font-semibold mb-4">Database Statistics</h3>
      <div className="space-y-2">
        <div className="flex justify-between">
          <span className="text-gray-600">Total Documents:</span>
          <span className="font-semibold">{data.total_documents}</span>
        </div>
        <div className="flex justify-between">
          <span className="text-gray-600">Collection:</span>
          <span className="font-mono text-sm">{data.collection_name}</span>
        </div>
        <div className="flex justify-between">
          <span className="text-gray-600">Vector Store:</span>
          <span className="text-sm">{data.vector_store}</span>
        </div>
      </div>
    </div>
  );
};

// ============= NEW COMPONENTS FOR DOCUMENT MANAGEMENT =============

// src/hooks/useDocuments.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { ingestService } from '../services/apiService';
import { toast } from 'react-hot-toast';

export const useDocuments = () => {
  return useQuery({
    queryKey: ['documents'],
    queryFn: ingestService.getDocuments,
  });
};

export const useDeleteDocument = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: ingestService.deleteDocument,
    onSuccess: (data) => {
      toast.success(`Deleted ${data.deleted_count} chunks`);
      queryClient.invalidateQueries({ queryKey: ['documents'] });
      queryClient.invalidateQueries({ queryKey: ['stats'] });
    },
    onError: (error: any) => {
      toast.error(`Failed to delete: ${error.response?.data?.error || error.message}`);
    },
  });
};

// src/components/DocumentManager.tsx
import React, { useState } from 'react';
import { useDocuments, useDeleteDocument } from '../hooks/useDocuments';
import { Trash2, FileText, Globe, Youtube, File } from 'lucide-react';

const getSourceIcon = (sourceType: string) => {
  switch (sourceType) {
    case 'pdf':
      return <FileText className="w-4 h-4 text-red-500" />;
    case 'txt':
      return <File className="w-4 h-4 text-gray-500" />;
    case 'web':
      return <Globe className="w-4 h-4 text-blue-500" />;
    case 'youtube':
      return <Youtube className="w-4 h-4 text-red-600" />;
    case 'image':
      return <File className="w-4 h-4 text-green-500" />;
    default:
      return <File className="w-4 h-4 text-gray-500" />;
  }
};

const getSourceName = (source: string) => {
  // Extract filename or domain from full path/URL
  if (source.startsWith('http')) {
    try {
      const url = new URL(source);
      return url.hostname + url.pathname.slice(0, 30);
    } catch {
      return source.slice(0, 40);
    }
  }
  // Get filename from path
  const parts = source.replace(/\\/g, '/').split('/');
  return parts[parts.length - 1] || source.slice(0, 40);
};

export const DocumentManager: React.FC = () => {
  const { data, isLoading, error } = useDocuments();
  const { mutate: deleteDoc, isPending: isDeleting } = useDeleteDocument();
  const [deletingSource, setDeletingSource] = useState<string | null>(null);

  const handleDelete = (source: string) => {
    if (confirm(`Delete all chunks from "${getSourceName(source)}"?`)) {
      setDeletingSource(source);
      deleteDoc(source, {
        onSettled: () => setDeletingSource(null),
      });
    }
  };

  if (isLoading) return <div className="p-4">Loading documents...</div>;
  if (error) return <div className="p-4 text-red-500">Error loading documents</div>;
  if (!data || data.documents.length === 0) {
    return (
      <div className="p-4 text-center text-gray-500">
        No documents uploaded yet.
      </div>
    );
  }

  return (
    <div className="bg-white rounded-lg shadow">
      <div className="p-4 border-b">
        <h3 className="text-lg font-semibold">Uploaded Documents</h3>
        <p className="text-sm text-gray-500">
          {data.total_sources} sources • {data.total_chunks} total chunks
        </p>
      </div>
      <ul className="divide-y">
        {data.documents.map((doc, index) => (
          <li
            key={index}
            className="p-4 flex items-center justify-between hover:bg-gray-50"
          >
            <div className="flex items-center gap-3 flex-1 min-w-0">
              {getSourceIcon(doc.source_type)}
              <div className="min-w-0 flex-1">
                <p className="font-medium text-gray-900 truncate" title={doc.source}>
                  {getSourceName(doc.source)}
                </p>
                <p className="text-xs text-gray-500">
                  {doc.source_type} • {doc.chunk_count} chunks
                </p>
              </div>
            </div>
            <button
              onClick={() => handleDelete(doc.source)}
              disabled={isDeleting && deletingSource === doc.source}
              className="p-2 text-red-500 hover:bg-red-50 rounded-lg transition-colors disabled:opacity-50"
              title="Delete document"
            >
              <Trash2 className="w-4 h-4" />
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
};

// src/components/DocumentSelector.tsx
import React from 'react';
import { useDocuments } from '../hooks/useDocuments';
import { Check } from 'lucide-react';

interface DocumentSelectorProps {
  selectedSources: string[];
  onSelectionChange: (sources: string[]) => void;
}

export const DocumentSelector: React.FC<DocumentSelectorProps> = ({
  selectedSources,
  onSelectionChange,
}) => {
  const { data, isLoading } = useDocuments();

  const toggleSource = (source: string) => {
    if (selectedSources.includes(source)) {
      onSelectionChange(selectedSources.filter((s) => s !== source));
    } else {
      onSelectionChange([...selectedSources, source]);
    }
  };

  const selectAll = () => {
    if (data) {
      onSelectionChange(data.documents.map((d) => d.source));
    }
  };

  const clearSelection = () => {
    onSelectionChange([]);
  };

  if (isLoading) return <div className="text-sm text-gray-500">Loading...</div>;
  if (!data || data.documents.length === 0) return null;

  return (
    <div className="bg-gray-50 rounded-lg p-3">
      <div className="flex items-center justify-between mb-2">
        <span className="text-sm font-medium text-gray-700">
          Chat with specific documents:
        </span>
        <div className="flex gap-2 text-xs">
          <button
            onClick={selectAll}
            className="text-blue-600 hover:underline"
          >
            Select All
          </button>
          <span className="text-gray-300">|</span>
          <button
            onClick={clearSelection}
            className="text-gray-600 hover:underline"
          >
            Clear
          </button>
        </div>
      </div>
      <div className="flex flex-wrap gap-2">
        {data.documents.map((doc, index) => {
          const isSelected = selectedSources.includes(doc.source);
          const name = doc.source.split('/').pop() || doc.source.slice(0, 20);
          
          return (
            <button
              key={index}
              onClick={() => toggleSource(doc.source)}
              className={`inline-flex items-center gap-1 px-2 py-1 rounded-full text-xs transition-colors ${
                isSelected
                  ? 'bg-blue-600 text-white'
                  : 'bg-white border border-gray-300 text-gray-700 hover:border-blue-400'
              }`}
              title={doc.source}
            >
              {isSelected && <Check className="w-3 h-3" />}
              <span className="truncate max-w-[120px]">{name}</span>
              <span className="text-opacity-70">({doc.chunk_count})</span>
            </button>
          );
        })}
      </div>
      {selectedSources.length > 0 && (
        <p className="mt-2 text-xs text-blue-600">
          Chatting with {selectedSources.length} selected document(s)
        </p>
      )}
    </div>
  );
};

// src/components/ChatBoxWithDocumentFilter.tsx
import React, { useState } from 'react';
import { useChat } from '../hooks/useChat';
import { ChatResponse } from '../types/api';
import { ChevronDown, ChevronUp } from 'lucide-react';
import { DocumentSelector } from './DocumentSelector';

export const ChatBoxWithDocumentFilter: React.FC = () => {
  const [question, setQuestion] = useState('');
  const [history, setHistory] = useState<ChatResponse[]>([]);
  const [expandedSources, setExpandedSources] = useState<Record<number, boolean>>({});
  const [selectedSources, setSelectedSources] = useState<string[]>([]);
  const { mutate: ask, isPending } = useChat();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!question.trim()) return;

    ask(
      { 
        question, 
        top_k: 5,
        sources: selectedSources.length > 0 ? selectedSources : undefined 
      },
      {
        onSuccess: (data) => {
          setHistory((prev) => [...prev, data]);
          setQuestion('');
        },
      }
    );
  };

  const toggleSources = (index: number) => {
    setExpandedSources((prev) => ({
      ...prev,
      [index]: !prev[index],
    }));
  };

  return (
    <div className="flex flex-col h-full">
      {/* Document Selector */}
      <div className="p-4 border-b">
        <DocumentSelector
          selectedSources={selectedSources}
          onSelectionChange={setSelectedSources}
        />
      </div>

      {/* Chat History */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {history.map((chat, index) => (
          <div key={index} className="space-y-2">
            {/* Question Bubble */}
            <div className="bg-blue-100 p-3 rounded-lg max-w-4xl">
              <p className="font-semibold text-blue-900 whitespace-pre-wrap break-words">
                Q: {chat.question}
              </p>
              {chat.filtered_sources && chat.filtered_sources.length > 0 && (
                <p className="text-xs text-blue-600 mt-1">
                  Filtered: {chat.filtered_sources.length} document(s)
                </p>
              )}
            </div>
            
            {/* Answer Bubble */}
            <div className="bg-gray-100 p-3 rounded-lg max-w-4xl">
              <p className="text-gray-800 whitespace-pre-wrap break-words leading-relaxed">
                A: {chat.answer}
              </p>
              
              {/* Sources Collapsible */}
              <div className="mt-3 border-t border-gray-300 pt-2">
                <button
                  onClick={() => toggleSources(index)}
                  className="flex items-center justify-between w-full text-xs text-gray-600 hover:text-gray-800"
                >
                  <span className="font-medium">
                    {chat.num_sources} sources • {chat.processing_time.toFixed(2)}s
                  </span>
                  {expandedSources[index] ? <ChevronUp size={16} /> : <ChevronDown size={16} />}
                </button>

                {expandedSources[index] && (
                  <div className="mt-2 space-y-2">
                    {chat.sources.map((source, sourceIndex) => (
                      <div key={sourceIndex} className="bg-white p-2 rounded border border-gray-200 text-xs">
                        <div className="flex items-start justify-between gap-2 mb-1">
                          <span className="font-mono text-blue-600 truncate flex-1">
                            {source.metadata.source}
                          </span>
                          {source.score !== undefined && (
                            <span className="bg-green-100 text-green-800 px-2 py-0.5 rounded font-semibold">
                              {(source.score * 100).toFixed(1)}%
                            </span>
                          )}
                        </div>
                        <p className="text-gray-700 whitespace-pre-wrap break-words line-clamp-3">
                          {source.content}
                        </p>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Input Form */}
      <form onSubmit={handleSubmit} className="border-t p-4">
        <div className="flex gap-2">
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder={selectedSources.length > 0 ? `Ask about ${selectedSources.length} selected docs...` : 'Ask a question...'}
            className="flex-1 px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            disabled={isPending}
          />
          <button
            type="submit"
            disabled={isPending || !question.trim()}
            className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50"
          >
            {isPending ? 'Asking...' : 'Ask'}
          </button>
        </div>
      </form>
    </div>
  );
};
```

---

## ⚠️ Error Handling

### Error Response Format
All errors follow this structure:

```typescript
{
  "success": false,
  "error": "Error message",
  "details": "Optional detailed error information"
}
```

### Common Error Codes

| Status Code | Meaning | Common Causes |
|-------------|---------|---------------|
| 400 | Bad Request | Missing/invalid parameters |
| 413 | Payload Too Large | File exceeds 16MB |
| 415 | Unsupported Media Type | Invalid file type |
| 422 | Unprocessable Entity | Validation failed |
| 500 | Internal Server Error | Server processing error |

### Error Handling Pattern

```typescript
// src/utils/errorHandler.ts
import { AxiosError } from 'axios';
import { ErrorResponse } from '../types/api';

export const handleApiError = (error: unknown): string => {
  if (error instanceof AxiosError) {
    const errorData = error.response?.data as ErrorResponse;
    
    if (errorData?.error) {
      return errorData.details 
        ? `${errorData.error}: ${errorData.details}` 
        : errorData.error;
    }
    
    // HTTP status-based messages
    switch (error.response?.status) {
      case 400:
        return 'Invalid request. Please check your input.';
      case 413:
        return 'File is too large. Maximum size is 16MB.';
      case 415:
        return 'Unsupported file type.';
      case 422:
        return 'Validation failed. Please check your input.';
      case 500:
        return 'Server error. Please try again later.';
      default:
        return 'An unexpected error occurred.';
    }
  }
  
  return 'Network error. Please check your connection.';
};

// Usage in component
import { handleApiError } from '../utils/errorHandler';

try {
  await ingestService.uploadFile(file);
} catch (error) {
  const message = handleApiError(error);
  toast.error(message);
}
```

---

## 🧪 Testing with cURL

### General Endpoints

```bash
# Get API info
curl http://localhost:5000/

# Basic health check
curl http://localhost:5000/health

# Full health check
curl http://localhost:5000/api/health/full
```

### Ingest Endpoints

```bash
# Upload file
curl -X POST http://localhost:5000/api/ingest/upload \
  -F "file=@document.pdf"

# Ingest web page
curl -X POST http://localhost:5000/api/ingest/web \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/article"}'

# Ingest YouTube
curl -X POST http://localhost:5000/api/ingest/youtube \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=VIDEO_ID"}'

# Get stats
curl http://localhost:5000/api/ingest/stats

# NEW: Get all documents/sources
curl http://localhost:5000/api/ingest/documents

# NEW: Delete a document by source
curl -X DELETE http://localhost:5000/api/ingest/documents \
  -H "Content-Type: application/json" \
  -d '{"source": "/path/to/file.pdf"}'
```

### Chat Endpoints

```bash
# Ask question (all documents)
curl -X POST http://localhost:5000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is this document about?",
    "top_k": 5
  }'

# NEW: Ask question (filtered by specific documents)
curl -X POST http://localhost:5000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is the main topic?",
    "top_k": 5,
    "sources": ["/path/to/file1.pdf", "https://example.com/article"]
  }'

# Search context (all documents)
curl -X POST http://localhost:5000/api/chat/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "machine learning",
    "top_k": 5
  }'

# NEW: Search context (filtered by specific documents)
curl -X POST http://localhost:5000/api/chat/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "machine learning",
    "top_k": 5,
    "sources": ["/path/to/specific.pdf"]
  }'

# Chat health
curl http://localhost:5000/api/chat/health
```

---

## 📦 Recommended Frontend Stack

### Core Dependencies
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.0",
    "axios": "^1.6.2",
    "@tanstack/react-query": "^5.12.0",
    "zustand": "^4.4.7",
    "react-hot-toast": "^2.4.1",
    "react-dropzone": "^14.2.3",
    "react-markdown": "^9.0.1",
    "lucide-react": "^0.294.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.43",
    "@types/react-dom": "^18.2.17",
    "typescript": "^5.3.3",
    "vite": "^5.0.8",
    "tailwindcss": "^3.3.6",
    "autoprefixer": "^10.4.16",
    "postcss": "^8.4.32"
  }
}
```

### Project Setup
```bash
# Create Vite project with React + TypeScript
npm create vite@latest frontend -- --template react-ts

# Navigate to project
cd frontend

# Install dependencies
npm install

# Install additional packages
npm install axios @tanstack/react-query zustand react-hot-toast react-dropzone react-markdown lucide-react

# Install Tailwind CSS
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p

# Start development server
npm run dev
```

### Vite Proxy Configuration
```typescript
// vite.config.ts
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:5000',
        changeOrigin: true,
      },
      '/health': {
        target: 'http://localhost:5000',
        changeOrigin: true,
      },
    },
  },
});
```

---

## 🎯 Next Steps

1. **Setup Project**: Use the recommended stack above
2. **Copy Code**: Use the TypeScript types and services
3. **Build UI**: Create components using the examples
4. **Test Integration**: Use cURL commands to verify backend
5. **Deploy**: Build frontend and connect to production backend

---

## 📞 Support

- **Backend Port**: `5000`
- **Frontend Port**: `3000` (recommended)
- **CORS**: Enabled for all origins
- **Max File Size**: 16MB
- **Timeout**: 30 seconds (adjustable)

---

## ✅ Complete Integration Checklist

- [ ] Install dependencies
- [ ] Configure Axios with base URL
- [ ] Set up TypeScript types
- [ ] Create API service layer
- [ ] Implement custom hooks
- [ ] Build UI components
- [ ] Add error handling
- [ ] Test all endpoints with cURL
- [ ] Configure Vite proxy
- [ ] Test frontend-backend integration
- [ ] Add loading states
- [ ] Add toast notifications
- [ ] Handle file uploads
- [ ] Display chat responses
- [ ] Show database statistics
- [ ] Implement health monitoring

---

**🎉 Happy Coding!**

For detailed backend API reference, see [API_DOCS.md](./API_DOCS.md)
