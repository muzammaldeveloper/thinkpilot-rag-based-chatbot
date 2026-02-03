import React, { useRef } from 'react';
import { DocumentFile } from '../types';
import { UploadIcon, FileTextIcon, TrashIcon, DatabaseIcon } from './Icons';

interface SidebarProps {
  documents: DocumentFile[];
  onUpload: (e: React.ChangeEvent<HTMLInputElement>) => void;
  onRemove: (id: string) => void;
  isOpen: boolean;
  toggleSidebar: () => void;
}

const Sidebar: React.FC<SidebarProps> = ({ documents, onUpload, onRemove, isOpen, toggleSidebar }) => {
  const fileInputRef = useRef<HTMLInputElement>(null);

  const formatSize = (bytes: number) => {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
  };

  const handleButtonClick = () => {
    fileInputRef.current?.click();
  };

  return (
    <>
      {/* Mobile Overlay */}
      {isOpen && (
        <div 
          className="fixed inset-0 bg-black/50 z-20 md:hidden" 
          onClick={toggleSidebar}
        ></div>
      )}

      {/* Sidebar Panel */}
      <aside 
        className={`
          fixed md:relative z-30 flex flex-col w-72 h-full bg-slate-900 border-r border-slate-800 transition-transform duration-300 ease-in-out
          ${isOpen ? 'translate-x-0' : '-translate-x-full md:translate-x-0'}
        `}
      >
        <div className="p-6 border-b border-slate-800 flex items-center gap-3">
          <div className="p-2 bg-indigo-500/10 rounded-lg">
             <DatabaseIcon className="text-indigo-400" size={24} />
          </div>
          <h1 className="text-xl font-bold text-white tracking-tight">ThinkPilot</h1>
        </div>

        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          <div className="flex flex-col gap-2">
            <h2 className="text-xs font-semibold text-slate-500 uppercase tracking-wider mb-2">Knowledge Base</h2>
            
            {documents.length === 0 ? (
              <div className="text-center py-8 px-4 border-2 border-dashed border-slate-800 rounded-xl bg-slate-900/50">
                <p className="text-sm text-slate-400 mb-1">No documents yet</p>
                <p className="text-xs text-slate-600">Upload text files to start chatting</p>
              </div>
            ) : (
              documents.map((doc) => (
                <div key={doc.id} className="group flex items-center justify-between p-3 bg-slate-800/50 hover:bg-slate-800 rounded-lg border border-slate-700/50 hover:border-indigo-500/30 transition-all">
                  <div className="flex items-center gap-3 overflow-hidden">
                    <FileTextIcon className="text-indigo-400 flex-shrink-0" size={18} />
                    <div className="flex flex-col min-w-0">
                      <span className="text-sm text-slate-200 truncate font-medium">{doc.name}</span>
                      <span className="text-[10px] text-slate-500">{formatSize(doc.size)}</span>
                    </div>
                  </div>
                  <button 
                    onClick={() => onRemove(doc.id)}
                    className="p-1.5 text-slate-500 hover:text-red-400 opacity-0 group-hover:opacity-100 transition-opacity"
                    title="Remove file"
                  >
                    <TrashIcon size={14} />
                  </button>
                </div>
              ))
            )}
          </div>
        </div>

        <div className="p-4 border-t border-slate-800 bg-slate-900">
          <input
            type="file"
            ref={fileInputRef}
            onChange={onUpload}
            className="hidden"
            accept=".txt,.md,.json,.csv,.js,.ts,.tsx,.py"
            multiple
          />
          <button
            onClick={handleButtonClick}
            className="w-full flex items-center justify-center gap-2 bg-indigo-600 hover:bg-indigo-500 text-white p-3 rounded-lg font-medium transition-all shadow-lg shadow-indigo-500/20 active:scale-95"
          >
            <UploadIcon size={18} />
            <span>Upload Documents</span>
          </button>
          <p className="text-[10px] text-center text-slate-500 mt-2">
            Supports .txt, .md, .json, .csv, code
          </p>
        </div>
      </aside>
    </>
  );
};

export default Sidebar;