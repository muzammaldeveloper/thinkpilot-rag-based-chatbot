import React, { useState, useEffect } from 'react';
import { TrashIcon, FileTextIcon, GlobeIcon, YoutubeIcon } from './Icons';
import { getAllDocuments, deleteDocument } from '../services/geminiService';
import { BackendDocument } from '../types';

interface DocumentManagerProps {
  onRefresh?: () => void;
}

const getSourceIcon = (sourceType: string, size: number = 16) => {
  switch (sourceType.toLowerCase()) {
    case 'pdf':
      return <FileTextIcon size={size} className="text-red-500" />;
    case 'txt':
    case 'text':
      return <FileTextIcon size={size} className="text-gray-500" />;
    case 'web':
      return <GlobeIcon size={size} className="text-blue-500" />;
    case 'youtube':
      return <YoutubeIcon size={size} className="text-red-600" />;
    case 'image':
      return <FileTextIcon size={size} className="text-green-500" />;
    default:
      return <FileTextIcon size={size} className="text-gray-500" />;
  }
};

const getSourceName = (source: string): string => {
  // Extract filename or domain from full path/URL
  if (source.startsWith('http')) {
    try {
      const url = new URL(source);
      return url.hostname + url.pathname.substring(0, 30);
    } catch {
      return source.substring(0, 40);
    }
  }
  // Get filename from path
  const parts = source.replace(/\\/g, '/').split('/');
  return parts[parts.length - 1] || source.substring(0, 40);
};

export const DocumentManager: React.FC<DocumentManagerProps> = ({ onRefresh }) => {
  const [documents, setDocuments] = useState<BackendDocument[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [deletingSource, setDeletingSource] = useState<string | null>(null);
  const [totalChunks, setTotalChunks] = useState(0);

  const loadDocuments = async () => {
    setIsLoading(true);
    setError(null);
    try {
      const result = await getAllDocuments();
      if (result.success) {
        setDocuments(result.documents);
        setTotalChunks(result.total_chunks);
      }
    } catch (err) {
      console.error('Failed to load documents:', err);
      setError(err instanceof Error ? err.message : 'Failed to load documents');
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    loadDocuments();
  }, []);

  const handleDelete = async (source: string) => {
    const docName = getSourceName(source);
    if (!confirm(`Delete all chunks from "${docName}"?\n\nThis action cannot be undone.`)) {
      return;
    }

    setDeletingSource(source);
    try {
      const result = await deleteDocument(source);
      if (result.success) {
        alert(`✅ Successfully deleted ${result.deleted_count} chunks from "${docName}"`);
        await loadDocuments();
        onRefresh?.();
      }
    } catch (err) {
      console.error('Delete error:', err);
      alert(`❌ Failed to delete: ${err instanceof Error ? err.message : 'Unknown error'}`);
    } finally {
      setDeletingSource(null);
    }
  };

  if (isLoading) {
    return (
      <div className="bg-white dark:bg-slate-800/50 rounded-xl border border-slate-200 dark:border-slate-700/50 p-6">
        <div className="flex items-center justify-center text-slate-500 dark:text-slate-400">
          <div className="flex gap-2 items-center">
            <div className="w-4 h-4 border-2 border-indigo-500 border-t-transparent rounded-full animate-spin"></div>
            <span>Loading documents...</span>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-white dark:bg-slate-800/50 rounded-xl border border-red-200 dark:border-red-800 p-6">
        <div className="text-center">
          <p className="text-red-600 dark:text-red-400 mb-3">Failed to load documents</p>
          <p className="text-sm text-slate-600 dark:text-slate-400 mb-4">{error}</p>
          <button
            onClick={loadDocuments}
            className="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors text-sm"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  if (documents.length === 0) {
    return (
      <div className="bg-white dark:bg-slate-800/50 rounded-xl border border-slate-200 dark:border-slate-700/50 p-8">
        <div className="text-center text-slate-500 dark:text-slate-400">
          <FileTextIcon size={48} className="mx-auto mb-3 opacity-30" />
          <p className="text-lg font-medium mb-1">No documents in vector database</p>
          <p className="text-sm">Upload documents in the Ingest tab to get started</p>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white dark:bg-slate-800/50 rounded-xl border border-slate-200 dark:border-slate-700/50 overflow-hidden">
      {/* Header */}
      <div className="px-6 py-4 border-b border-slate-200 dark:border-slate-700/50 bg-slate-50 dark:bg-slate-900/30">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-lg font-semibold text-slate-900 dark:text-white">
              Vector Database Documents
            </h3>
            <p className="text-sm text-slate-600 dark:text-slate-400 mt-1">
              {documents.length} source{documents.length !== 1 ? 's' : ''} • {totalChunks} total chunks
            </p>
          </div>
          <button
            onClick={loadDocuments}
            disabled={isLoading}
            className="px-3 py-1.5 text-sm bg-white dark:bg-slate-800 border border-slate-300 dark:border-slate-600 rounded-lg hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors disabled:opacity-50"
          >
            Refresh
          </button>
        </div>
      </div>

      {/* Document List */}
      <ul className="divide-y divide-slate-200 dark:divide-slate-700/50">
        {documents.map((doc, index) => (
          <li
            key={index}
            className="px-6 py-4 hover:bg-slate-50 dark:hover:bg-slate-900/20 transition-colors"
          >
            <div className="flex items-start gap-3">
              {/* Icon */}
              <div className="flex-shrink-0 mt-1">
                {getSourceIcon(doc.source_type, 20)}
              </div>

              {/* Content */}
              <div className="flex-1 min-w-0">
                <div className="flex items-start justify-between gap-3 mb-1">
                  <div className="flex-1 min-w-0">
                    <h4 className="text-sm font-medium text-slate-900 dark:text-white truncate" title={doc.source}>
                      {getSourceName(doc.source)}
                    </h4>
                    <p className="text-xs text-slate-500 dark:text-slate-400 truncate mt-0.5" title={doc.source}>
                      {doc.source}
                    </p>
                  </div>
                  
                  {/* Delete Button */}
                  <button
                    onClick={() => handleDelete(doc.source)}
                    disabled={deletingSource === doc.source}
                    className="flex-shrink-0 p-1.5 text-slate-400 hover:text-red-500 dark:hover:text-red-400 hover:bg-red-50 dark:hover:bg-red-900/20 rounded transition-colors disabled:opacity-50"
                    title="Delete document"
                  >
                    {deletingSource === doc.source ? (
                      <div className="w-4 h-4 border-2 border-red-500 border-t-transparent rounded-full animate-spin"></div>
                    ) : (
                      <TrashIcon size={16} />
                    )}
                  </button>
                </div>

                {/* Metadata */}
                <div className="flex items-center gap-4 text-xs text-slate-600 dark:text-slate-400">
                  <span className="flex items-center gap-1">
                    <span className="font-medium">{doc.chunk_count}</span> chunks
                  </span>
                  <span className="flex items-center gap-1">
                    Type: <span className="font-medium">{doc.source_type}</span>
                  </span>
                  <span className="text-[10px] text-slate-400 dark:text-slate-500">
                    {doc.doc_ids.length} IDs
                  </span>
                </div>
              </div>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
};
