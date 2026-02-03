import React, { useState, useEffect } from 'react';
import { CheckCircleIcon, FileTextIcon, GlobeIcon, YoutubeIcon } from './Icons';
import { getAllDocuments } from '../services/geminiService';
import { BackendDocument } from '../types';

interface DocumentSelectorProps {
  selectedSources: string[];
  onSelectionChange: (sources: string[]) => void;
}

const getSourceIcon = (sourceType: string, size: number = 14) => {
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
  if (source.startsWith('http')) {
    try {
      const url = new URL(source);
      const path = url.pathname.split('/').pop() || url.hostname;
      return path.length > 30 ? path.substring(0, 27) + '...' : path;
    } catch {
      return source.substring(0, 30);
    }
  }
  const parts = source.replace(/\\/g, '/').split('/');
  const filename = parts[parts.length - 1] || source;
  return filename.length > 30 ? filename.substring(0, 27) + '...' : filename;
};

export const DocumentSelector: React.FC<DocumentSelectorProps> = ({
  selectedSources,
  onSelectionChange,
}) => {
  const [documents, setDocuments] = useState<BackendDocument[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isExpanded, setIsExpanded] = useState(false);

  useEffect(() => {
    loadDocuments();
  }, []);

  const loadDocuments = async () => {
    setIsLoading(true);
    try {
      const result = await getAllDocuments();
      if (result.success) {
        setDocuments(result.documents);
      }
    } catch (err) {
      console.error('Failed to load documents:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const toggleSource = (source: string) => {
    if (selectedSources.includes(source)) {
      onSelectionChange(selectedSources.filter((s) => s !== source));
    } else {
      onSelectionChange([...selectedSources, source]);
    }
  };

  const selectAll = () => {
    onSelectionChange(documents.map((d) => d.source));
  };

  const clearSelection = () => {
    onSelectionChange([]);
  };

  if (isLoading) {
    return (
      <div className="text-xs text-slate-500 dark:text-slate-400 px-3 py-2">
        Loading documents...
      </div>
    );
  }

  if (documents.length === 0) {
    return null;
  }

  return (
    <div className="bg-slate-50 dark:bg-slate-900/30 border border-slate-200 dark:border-slate-700/50 rounded-xl overflow-hidden">
      {/* Header */}
      <button
        onClick={() => setIsExpanded(!isExpanded)}
        className="w-full px-4 py-3 flex items-center justify-between hover:bg-slate-100 dark:hover:bg-slate-800/50 transition-colors"
      >
        <div className="flex items-center gap-2">
          <svg 
            className={`w-4 h-4 text-slate-600 dark:text-slate-400 transition-transform ${isExpanded ? 'rotate-90' : ''}`}
            fill="none" 
            stroke="currentColor" 
            viewBox="0 0 24 24"
          >
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
          </svg>
          <span className="text-sm font-medium text-slate-700 dark:text-slate-300">
            Filter by Documents
          </span>
          {selectedSources.length > 0 && (
            <span className="px-2 py-0.5 bg-indigo-100 dark:bg-indigo-900/30 text-indigo-700 dark:text-indigo-300 text-xs rounded-full font-medium">
              {selectedSources.length} selected
            </span>
          )}
        </div>
        {selectedSources.length === 0 ? (
          <span className="text-xs text-slate-500 dark:text-slate-400">
            All documents ({documents.length})
          </span>
        ) : (
          <button
            onClick={(e) => {
              e.stopPropagation();
              clearSelection();
            }}
            className="text-xs text-indigo-600 dark:text-indigo-400 hover:underline"
          >
            Clear filter
          </button>
        )}
      </button>

      {/* Expandable Content */}
      {isExpanded && (
        <div className="px-4 pb-3 border-t border-slate-200 dark:border-slate-700/50">
          {/* Action Buttons */}
          <div className="flex gap-2 py-2">
            <button
              onClick={selectAll}
              disabled={selectedSources.length === documents.length}
              className="px-3 py-1 text-xs bg-white dark:bg-slate-800 border border-slate-300 dark:border-slate-600 rounded hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Select All
            </button>
            <button
              onClick={clearSelection}
              disabled={selectedSources.length === 0}
              className="px-3 py-1 text-xs bg-white dark:bg-slate-800 border border-slate-300 dark:border-slate-600 rounded hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Clear All
            </button>
          </div>

          {/* Document List */}
          <div className="space-y-1 max-h-60 overflow-y-auto custom-scrollbar">
            {documents.map((doc, index) => {
              const isSelected = selectedSources.includes(doc.source);
              return (
                <button
                  key={index}
                  onClick={() => toggleSource(doc.source)}
                  className={`w-full px-3 py-2 rounded-lg text-left transition-all flex items-center gap-2 ${
                    isSelected
                      ? 'bg-indigo-100 dark:bg-indigo-900/30 border border-indigo-300 dark:border-indigo-700'
                      : 'bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-indigo-300 dark:hover:border-indigo-700'
                  }`}
                >
                  {/* Checkbox */}
                  <div className={`flex-shrink-0 w-4 h-4 rounded border-2 flex items-center justify-center transition-colors ${
                    isSelected
                      ? 'bg-indigo-600 border-indigo-600'
                      : 'border-slate-300 dark:border-slate-600'
                  }`}>
                    {isSelected && <CheckCircleIcon size={12} className="text-white" />}
                  </div>

                  {/* Icon */}
                  <div className="flex-shrink-0">
                    {getSourceIcon(doc.source_type)}
                  </div>

                  {/* Name and Info */}
                  <div className="flex-1 min-w-0">
                    <div className={`text-sm font-medium truncate ${
                      isSelected
                        ? 'text-indigo-900 dark:text-indigo-100'
                        : 'text-slate-700 dark:text-slate-300'
                    }`} title={doc.source}>
                      {getSourceName(doc.source)}
                    </div>
                    <div className="text-xs text-slate-500 dark:text-slate-400">
                      {doc.chunk_count} chunks • {doc.source_type}
                    </div>
                  </div>
                </button>
              );
            })}
          </div>

          {/* Info Message */}
          {selectedSources.length > 0 && (
            <div className="mt-3 p-2 bg-indigo-50 dark:bg-indigo-900/20 border border-indigo-200 dark:border-indigo-800 rounded text-xs text-indigo-700 dark:text-indigo-300">
              💡 AI will only search in the {selectedSources.length} selected document{selectedSources.length !== 1 ? 's' : ''}
            </div>
          )}
        </div>
      )}
    </div>
  );
};
