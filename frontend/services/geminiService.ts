import { Message, MessageRole } from "../types";

// Base URL for RAG Chatbot API
const API_BASE_URL = 'http://localhost:5000';

/**
 * API Response types
 */
interface ChatAskResponse {
  success: boolean;
  question: string;
  answer: string;
  context: string;
  sources: Array<{
    content: string;
    source: string;
    score: number;
  }>;
  num_sources: number;
  error?: string;
}

interface IngestResponse {
  success: boolean;
  message: string;
  filename?: string;
  url?: string;
  file_type?: string;
  num_chunks: number;
  doc_ids: string[];
  error?: string;
}

interface StatsResponse {
  success: boolean;
  total_documents: number;
  collection_name: string;
  error?: string;
}

interface DocumentsResponse {
  success: boolean;
  documents: Array<{
    source: string;
    source_type: string;
    chunk_count: number;
    doc_ids: string[];
  }>;
  total_sources: number;
  total_chunks: number;
  error?: string;
}

interface DeleteDocumentResponse {
  success: boolean;
  deleted_count: number;
  source: string;
  message: string;
  error?: string;
}

/**
 * Upload a file to the RAG system
 */
export const uploadFile = async (file: File): Promise<IngestResponse> => {
  try {
    console.log('Uploading file:', file.name, 'Size:', file.size, 'Type:', file.type);
    
    const formData = new FormData();
    formData.append('file', file);

    const response = await fetch(`${API_BASE_URL}/api/ingest/upload`, {
      method: 'POST',
      body: formData,
    });

    console.log('Upload response status:', response.status);

    if (!response.ok) {
      const error = await response.json().catch(() => ({ error: `HTTP ${response.status}: ${response.statusText}` }));
      throw new Error(error.error || 'Failed to upload file');
    }

    const result = await response.json();
    console.log('Upload successful:', result);
    return result;
  } catch (error) {
    console.error('Upload error details:', error);
    if (error instanceof TypeError && error.message.includes('fetch')) {
      throw new Error('Cannot connect to backend server. Please ensure the RAG API is running on http://localhost:5000');
    }
    throw error;
  }
};

/**
 * Ingest a web URL
 */
export const ingestWebUrl = async (url: string): Promise<IngestResponse> => {
  try {
    console.log('Ingesting web URL:', url);
    
    const response = await fetch(`${API_BASE_URL}/api/ingest/web`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ url }),
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ error: `HTTP ${response.status}` }));
      throw new Error(error.error || 'Failed to ingest web content');
    }

    const result = await response.json();
    console.log('Web ingest successful:', result);
    return result;
  } catch (error) {
    console.error('Web ingest error:', error);
    if (error instanceof TypeError && error.message.includes('fetch')) {
      throw new Error('Cannot connect to backend server. Please ensure the RAG API is running on http://localhost:5000');
    }
    throw error;
  }
};

/**
 * Ingest a YouTube video
 */
export const ingestYouTube = async (url: string): Promise<IngestResponse> => {
  try {
    console.log('Ingesting YouTube URL:', url);
    
    const response = await fetch(`${API_BASE_URL}/api/ingest/youtube`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ url }),
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ error: `HTTP ${response.status}` }));
      throw new Error(error.error || 'Failed to ingest YouTube content');
    }

    const result = await response.json();
    console.log('YouTube ingest successful:', result);
    return result;
  } catch (error) {
    console.error('YouTube ingest error:', error);
    if (error instanceof TypeError && error.message.includes('fetch')) {
      throw new Error('Cannot connect to backend server. Please ensure the RAG API is running on http://localhost:5000');
    }
    throw error;
  }
};

/**
 * Get ingestion statistics
 */
export const getIngestStats = async (): Promise<StatsResponse> => {
  const response = await fetch(`${API_BASE_URL}/api/ingest/stats`);

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to get stats');
  }

  return response.json();
};

/**
 * Get all documents/sources from the vector store
 */
export const getAllDocuments = async (): Promise<DocumentsResponse> => {
  try {
    console.log('Fetching all documents from vector store');
    
    const response = await fetch(`${API_BASE_URL}/api/ingest/documents`);

    if (!response.ok) {
      const error = await response.json().catch(() => ({ error: `HTTP ${response.status}` }));
      throw new Error(error.error || 'Failed to get documents');
    }

    const result = await response.json();
    console.log('Documents fetched:', result.total_sources, 'sources');
    return result;
  } catch (error) {
    console.error('Get documents error:', error);
    if (error instanceof TypeError && error.message.includes('fetch')) {
      throw new Error('Cannot connect to backend server. Please ensure the RAG API is running on http://localhost:5000');
    }
    throw error;
  }
};

/**
 * Delete a document by source
 */
export const deleteDocument = async (source: string): Promise<DeleteDocumentResponse> => {
  try {
    console.log('Deleting document:', source);
    
    const response = await fetch(`${API_BASE_URL}/api/ingest/documents`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ source }),
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ error: `HTTP ${response.status}` }));
      throw new Error(error.error || 'Failed to delete document');
    }

    const result = await response.json();
    console.log('Document deleted:', result.deleted_count, 'chunks');
    return result;
  } catch (error) {
    console.error('Delete document error:', error);
    if (error instanceof TypeError && error.message.includes('fetch')) {
      throw new Error('Cannot connect to backend server. Please ensure the RAG API is running on http://localhost:5000');
    }
    throw error;
  }
};

/**
 * Ask a question using RAG (Retrieval Augmented Generation)
 * @param question - The question to ask
 * @param topK - Number of context documents to use
 * @param sources - Optional array of source paths to filter by
 */
export const askQuestion = async (
  question: string,
  topK: number = 5,
  sources?: string[]
): Promise<ChatAskResponse> => {
  const payload: any = { question, top_k: topK };
  if (sources && sources.length > 0) {
    payload.sources = sources;
  }

  const response = await fetch(`${API_BASE_URL}/api/chat/ask`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to get answer');
  }

  return response.json();
};

/**
 * Generates a RAG-based response (wrapper for backward compatibility)
 * Returns both the answer text and sources separately
 * @param query - The question to ask
 * @param documents - Not used anymore (kept for backward compatibility)
 * @param chatHistory - Not used anymore (kept for backward compatibility)
 * @param filterSources - Optional array of source paths to filter by
 */
export const generateRAGResponse = async (
  query: string,
  documents: any[],
  chatHistory: Message[],
  filterSources?: string[]
): Promise<{ answer: string; sources?: Array<{ content: string; source: string; score: number }> }> => {
  try {
    const response = await askQuestion(query, 5, filterSources);
    
    if (!response.success) {
      throw new Error(response.error || 'Failed to generate response');
    }

    return {
      answer: response.answer,
      sources: response.sources
    };

  } catch (error) {
    console.error("RAG API Error:", error);
    throw new Error(error instanceof Error ? error.message : "Failed to process your request. Please check your connection.");
  }
};