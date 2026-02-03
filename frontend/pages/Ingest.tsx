import React, { useState, useRef } from 'react';
import { v4 as uuidv4 } from 'uuid';
import { Card, Button, Input } from '../components/Shared';
import { UploadIcon, YoutubeIcon, GlobeIcon, FileTextIcon, CheckCircleIcon, TrashIcon } from '../components/Icons';
import { DocumentFile } from '../types';
import { uploadFile, ingestWebUrl, ingestYouTube } from '../services/geminiService';
import { DocumentManager } from '../components/DocumentManager';

interface IngestProps {
  documents: DocumentFile[];
  onAddDocument: (doc: DocumentFile) => void;
  onRemoveDocument: (id: string) => void;
  onComplete: () => void;
}

type TabType = 'file' | 'web' | 'youtube';

export const Ingest: React.FC<IngestProps> = ({ documents, onAddDocument, onRemoveDocument, onComplete }) => {
  const [activeTab, setActiveTab] = useState<TabType>('file');
  const [urlInput, setUrlInput] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const files = event.target.files;
    if (!files || files.length === 0) return;

    setIsProcessing(true);

    try {
      for (let i = 0; i < files.length; i++) {
        const file = files[i];
        
        console.log(`Uploading file ${i + 1}/${files.length}:`, file.name);
        
        // Upload to backend API
        const result = await uploadFile(file);
        
        if (result.success) {
          // Add to local state for display
          onAddDocument({
            id: uuidv4(),
            name: result.filename || file.name,
            content: `File uploaded successfully (${result.num_chunks} chunks ingested)`,
            type: result.file_type || file.type,
            size: file.size,
            sourceType: 'file',
            uploadedAt: new Date(),
            docIds: result.doc_ids
          });
          console.log('Document added to state:', result.filename);
        }
      }
    } catch (error) {
      console.error('Upload error:', error);
      const errorMessage = error instanceof Error ? error.message : 'Failed to upload file';
      alert(`Upload Error: ${errorMessage}\n\nPlease check:\n1. Backend is running on http://localhost:5000\n2. File size is under 16MB\n3. File type is supported (PDF, TXT, Images)`);
    } finally {
      setIsProcessing(false);
      if (fileInputRef.current) fileInputRef.current.value = '';
    }
  };

  const handleUrlIngest = async (type: 'web' | 'youtube') => {
    if (!urlInput.trim()) return;
    
    setIsProcessing(true);

    try {
      const isYoutube = type === 'youtube';
      console.log(`Ingesting ${isYoutube ? 'YouTube' : 'Web'} URL:`, urlInput);
      
      const result = isYoutube 
        ? await ingestYouTube(urlInput)
        : await ingestWebUrl(urlInput);

      if (result.success) {
        onAddDocument({
          id: uuidv4(),
          name: isYoutube ? 'YouTube Video Transcript' : 'Web Page Content',
          content: `Content ingested successfully (${result.num_chunks} chunks)`,
          type: 'text/plain',
          sourceType: type,
          url: result.url || urlInput,
          uploadedAt: new Date(),
          docIds: result.doc_ids
        });
        setUrlInput('');
        console.log('URL content ingested successfully');
      }
    } catch (error) {
      console.error('Ingest error:', error);
      const errorMessage = error instanceof Error ? error.message : 'Failed to ingest content';
      alert(`Ingest Error: ${errorMessage}\n\nPlease check:\n1. Backend is running on http://localhost:5000\n2. URL is valid and accessible\n3. For YouTube: Video has captions available`);
    } finally {
      setIsProcessing(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto py-8 animate-fadeIn">
      {/* Document Manager Section */}
      <Card className="mb-8">
        <h2 className="text-2xl font-bold mb-6 text-gray-900 dark:text-gray-100">
          Document Management
        </h2>
        <DocumentManager />
      </Card>

      <div className="text-center mb-10">
        <h2 className="text-3xl font-bold text-slate-900 dark:text-white mb-3">Add Knowledge Sources</h2>
        <p className="text-slate-600 dark:text-slate-400">Connect your data to begin the analysis. We support files, websites, and video transcripts.</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Left Column: Input Forms */}
        <div className="lg:col-span-2 space-y-6 order-2 lg:order-1">
          {/* Tabs */}
          <div className="flex p-1 bg-slate-100 dark:bg-slate-900 rounded-xl border border-slate-200 dark:border-slate-800">
            {[
              { id: 'file', label: 'Upload Files', icon: <UploadIcon size={16} /> },
              { id: 'web', label: 'Web URL', icon: <GlobeIcon size={16} /> },
              { id: 'youtube', label: 'YouTube', icon: <YoutubeIcon size={16} /> },
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id as TabType)}
                className={`
                  flex-1 flex items-center justify-center gap-2 py-2.5 rounded-lg text-sm font-medium transition-all
                  ${activeTab === tab.id 
                    ? 'bg-indigo-600 text-white shadow-lg' 
                    : 'text-slate-500 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white hover:bg-slate-200 dark:hover:bg-white/5'}
                `}
              >
                {tab.icon}
                <span className="hidden sm:inline">{tab.label}</span>
                <span className="sm:hidden">{tab.label.split(' ')[0]}</span>
              </button>
            ))}
          </div>

          <Card className="p-8 min-h-[300px] flex flex-col justify-center">
            {activeTab === 'file' && (
              <div 
                className="flex flex-col items-center justify-center border-2 border-dashed border-slate-300 dark:border-slate-700 rounded-2xl p-10 hover:border-indigo-500/50 hover:bg-indigo-50/50 dark:hover:bg-indigo-500/5 transition-all cursor-pointer group"
                onClick={() => fileInputRef.current?.click()}
              >
                <div className="w-16 h-16 rounded-full bg-slate-100 dark:bg-slate-800 flex items-center justify-center mb-4 group-hover:scale-110 transition-transform">
                  <UploadIcon className="text-indigo-500 dark:text-indigo-400" size={32} />
                </div>
                <h3 className="text-lg font-semibold text-slate-900 dark:text-white mb-2 text-center">Drop files or click</h3>
                <p className="text-sm text-slate-500 text-center max-w-xs">
                  Support for PDF, TXT, and Images (JPEG, PNG, GIF, TIFF, BMP). Max 16MB per file.
                </p>
                <input 
                  type="file" 
                  ref={fileInputRef}
                  className="hidden" 
                  multiple 
                  onChange={handleFileUpload}
                  accept=".pdf,.txt,.jpeg,.jpg,.png,.gif,.tiff,.bmp"
                />
              </div>
            )}

            {activeTab === 'web' && (
              <div className="flex flex-col gap-4">
                <div className="text-center mb-4">
                   <div className="w-12 h-12 rounded-full bg-blue-500/10 text-blue-600 dark:text-blue-400 flex items-center justify-center mx-auto mb-3">
                     <GlobeIcon size={24} />
                   </div>
                   <h3 className="text-lg font-semibold text-slate-900 dark:text-white">Ingest Web Content</h3>
                </div>
                <Input 
                  placeholder="https://example.com/article" 
                  value={urlInput}
                  onChange={(e) => setUrlInput(e.target.value)}
                />
                <Button 
                  onClick={() => handleUrlIngest('web')} 
                  isLoading={isProcessing}
                  disabled={!urlInput}
                >
                  Fetch Content
                </Button>
              </div>
            )}

            {activeTab === 'youtube' && (
              <div className="flex flex-col gap-4">
                <div className="text-center mb-4">
                   <div className="w-12 h-12 rounded-full bg-red-500/10 text-red-600 dark:text-red-400 flex items-center justify-center mx-auto mb-3">
                     <YoutubeIcon size={24} />
                   </div>
                   <h3 className="text-lg font-semibold text-slate-900 dark:text-white">Extract Video Transcript</h3>
                </div>
                <Input 
                  placeholder="https://youtube.com/watch?v=..." 
                  value={urlInput}
                  onChange={(e) => setUrlInput(e.target.value)}
                />
                <Button 
                  onClick={() => handleUrlIngest('youtube')} 
                  isLoading={isProcessing}
                  disabled={!urlInput}
                >
                  Process Video
                </Button>
              </div>
            )}
          </Card>
        </div>

        {/* Right Column: List */}
        <div className="space-y-4 order-1 lg:order-2">
          <div className="flex items-center justify-between text-slate-500 dark:text-slate-300 px-1">
             <span className="text-sm font-semibold uppercase tracking-wider">Ingested Sources</span>
             <span className="text-xs bg-slate-200 dark:bg-slate-800 px-2 py-1 rounded-full">{documents.length}</span>
          </div>
          
          <div className="space-y-3 max-h-[300px] lg:h-[400px] lg:max-h-none overflow-y-auto pr-2 custom-scrollbar">
            {documents.length === 0 ? (
              <div className="text-center py-12 text-slate-500 bg-slate-100 dark:bg-slate-900/50 rounded-xl border border-dashed border-slate-300 dark:border-slate-800">
                No sources added yet
              </div>
            ) : (
              documents.map((doc) => (
                <div key={doc.id} className="bg-white dark:bg-slate-800/50 border border-slate-200 dark:border-slate-700/50 p-3 rounded-xl flex items-start gap-3 group hover:border-indigo-500/30 transition-all shadow-sm">
                  <div className="mt-1 text-indigo-500 dark:text-indigo-400">
                    {doc.sourceType === 'youtube' ? <YoutubeIcon size={16} /> : 
                     doc.sourceType === 'web' ? <GlobeIcon size={16} /> : 
                     <FileTextIcon size={16} />}
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-slate-700 dark:text-slate-200 truncate">{doc.name}</p>
                    <p className="text-xs text-slate-500 truncate">{doc.url || 'Local File'}</p>
                  </div>
                  <button 
                    onClick={() => onRemoveDocument(doc.id)}
                    className="p-1.5 text-slate-400 hover:text-red-500 dark:hover:text-red-400 opacity-100 lg:opacity-0 lg:group-hover:opacity-100 transition-opacity"
                  >
                    <TrashIcon size={14} />
                  </button>
                </div>
              ))
            )}
          </div>

          {documents.length > 0 && (
             <Button className="w-full" onClick={onComplete}>
               Start Chatting
               <CheckCircleIcon size={18} />
             </Button>
          )}
        </div>
      </div>
    </div>
  );
};