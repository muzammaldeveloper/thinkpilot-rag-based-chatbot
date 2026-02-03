import React, { useState, useRef, useEffect } from 'react';
import { v4 as uuidv4 } from 'uuid';
import { Button } from '../components/Shared';
import ChatMessage from '../components/ChatMessage';
import { SendIcon, TrashIcon } from '../components/Icons';
import { DocumentFile, Message, MessageRole } from '../types';
import { generateRAGResponse } from '../services/geminiService';
import { DocumentSelector } from '../components/DocumentSelector';

interface ChatProps {
  documents: DocumentFile[];
  messages: Message[];
  setMessages: React.Dispatch<React.SetStateAction<Message[]>>;
}

export const Chat: React.FC<ChatProps> = ({ documents, messages, setMessages }) => {
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [selectedSources, setSelectedSources] = useState<string[]>([]);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSendMessage = async (e?: React.FormEvent) => {
    e?.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMsg: Message = {
      id: uuidv4(),
      role: MessageRole.USER,
      text: input,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setIsLoading(true);

    try {
      // The backend now handles all document retrieval via the RAG system
      // Pass selected sources for filtering (empty array = all documents)
      const filterSources = selectedSources.length > 0 ? selectedSources : undefined;
      const response = await generateRAGResponse(userMsg.text, documents, messages, filterSources);
      
      const botMsg: Message = {
        id: uuidv4(),
        role: MessageRole.MODEL,
        text: response.answer,
        timestamp: new Date(),
        sources: response.sources
      };
      setMessages(prev => [...prev, botMsg]);
    } catch (error) {
      const errorMsg: Message = {
        id: uuidv4(),
        role: MessageRole.MODEL,
        text: error instanceof Error ? error.message : "I encountered an error processing your request. Please try again.",
        timestamp: new Date(),
        isError: true
      };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleClearChat = () => {
    setMessages([
        {
          id: 'welcome',
          role: MessageRole.MODEL,
          text: "Hello! I'm ready to answer questions about your ingested documents in the RAG database.",
          timestamp: new Date()
        }
    ]);
  };

  return (
    // Use dvh (dynamic viewport height) for better mobile browser support
    // Height calculation subtracts navbar and padding to prevent double scrollbars
    <div className="flex flex-col h-[calc(100dvh-6rem)] animate-fadeIn">
      {/* Document Filter Section */}
      <div className="flex-shrink-0 px-4 pt-4">
        <DocumentSelector
          selectedSources={selectedSources}
          onSelectionChange={setSelectedSources}
        />
      </div>

      {/* Messages Area */}
      <div className="flex-1 overflow-y-auto pr-2 px-4 custom-scrollbar space-y-6 pb-4 min-h-0 mt-4">
        {documents.length === 0 && (
           <div className="flex flex-col items-center justify-center h-full text-center text-slate-400 opacity-60">
              <p>No documents found.</p>
              <p className="text-sm">Please go to the Ingest tab to upload content.</p>
           </div>
        )}
        
        {messages.map((msg) => (
          <ChatMessage key={msg.id} message={msg} />
        ))}

        {isLoading && (
          <div className="flex justify-start w-full animate-fadeIn">
            <div className="bg-white dark:bg-slate-800/50 border border-slate-200 dark:border-slate-700/50 rounded-2xl p-4 flex items-center gap-3 shadow-sm">
               <div className="flex gap-1">
                 <span className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></span>
                 <span className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></span>
                 <span classNamepx-4 ="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></span>
               </div>
               <span className="text-sm text-slate-500 dark:text-slate-400">Searching knowledge base...</span>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="mt-4 pb-2 relative z-10 shrink-0">
        <form onSubmit={handleSendMessage} className="relative">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder={documents.length === 0 ? "Upload documents first..." : "Ask a question..."}
            className="w-full bg-white dark:bg-slate-900/80 border border-slate-200 dark:border-slate-700 rounded-2xl pl-6 pr-32 py-4 text-slate-900 dark:text-slate-200 placeholder-slate-400 dark:placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 focus:border-indigo-500 shadow-xl transition-all"
            disabled={isLoading || documents.length === 0}
          />
          <div className="absolute right-2 top-1/2 -translate-y-1/2 flex items-center gap-2">
            {messages.length > 1 && (
               <button 
                 type="button"
                 onClick={handleClearChat}
                 className="p-2 text-slate-400 hover:text-red-500 transition-colors"
                 title="Clear Chat"
               >
                 <TrashIcon size={18} />
               </button>
            )}
            <Button 
              type="submit"
              disabled={!input.trim() || isLoading || documents.length === 0}
              className="px-4 py-2 rounded-lg"
            >
              <SendIcon size={18} />
            </Button>
          </div>
        </form>
        <div className="text-center mt-2 hidden sm:block">
            <span className="text-[10px] text-slate-500 dark:text-slate-500">
               AI can make mistakes. Double check important info.
            </span>
        </div>
      </div>
    </div>
  );
};