export type SourceType = 'file' | 'web' | 'youtube';

export interface DocumentFile {
  id: string;
  name: string;
  content: string;
  type: string;
  size?: number;
  sourceType: SourceType;
  url?: string;
  uploadedAt: Date;
  docIds?: string[]; // Document IDs from the backend
  source?: string; // Backend source path for deletion/filtering
}

// Backend document info from /api/ingest/documents
export interface BackendDocument {
  source: string;
  source_type: string;
  chunk_count: number;
  doc_ids: string[];
}

export enum MessageRole {
  USER = 'user',
  MODEL = 'model',
  SYSTEM = 'system'
}

export interface Message {
  id: string;
  role: MessageRole;
  text: string;
  timestamp: Date;
  isError?: boolean;
  sources?: Array<{
    content: string;
    source: string;
    score: number;
  }>;
}

export interface ChatState {
  messages: Message[];
  isLoading: boolean;
  documents: DocumentFile[];
}

export interface IconProps {
  className?: string;
  size?: number;
}

export type PageView = 'home' | 'ingest' | 'chat' | 'settings';