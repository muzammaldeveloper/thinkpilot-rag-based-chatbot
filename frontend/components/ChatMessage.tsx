import React, { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import { Message, MessageRole } from '../types';
import { BotIcon, UserIcon } from './Icons';

interface ChatMessageProps {
  message: Message;
}

const ChatMessage: React.FC<ChatMessageProps> = ({ message }) => {
  const isUser = message.role === MessageRole.USER;
  const [isSourcesExpanded, setIsSourcesExpanded] = useState(false);

  return (
    <div className={`flex w-full ${isUser ? 'justify-end' : 'justify-start'} animate-fadeIn`}>
      <div 
        className={`
          flex gap-4 max-w-3xl w-full p-4 md:p-6 rounded-2xl shadow-sm transition-colors duration-300
          ${isUser 
            ? 'bg-indigo-50 border border-indigo-100 dark:bg-indigo-600/10 dark:border-indigo-500/20' 
            : 'bg-white border border-slate-200 dark:bg-slate-800/50 dark:border-slate-700/50'}
        `}
      >
        <div className={`
            flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center mt-1
            ${isUser ? 'bg-indigo-500 text-white' : 'bg-emerald-500 text-white'}
        `}>
          {isUser ? <UserIcon size={16} /> : <BotIcon size={16} />}
        </div>
        
        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 mb-1">
            <span className={`text-xs font-bold ${isUser ? 'text-indigo-600 dark:text-indigo-300' : 'text-emerald-600 dark:text-emerald-300'}`}>
              {isUser ? 'You' : 'ThinkPilot AI'}
            </span>
            <span className="text-[10px] text-slate-400">
              {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
            </span>
          </div>
          
          <div className={`prose prose-sm max-w-none leading-relaxed dark:prose-invert text-slate-700 dark:text-slate-300 ${message.isError ? 'text-red-500 dark:text-red-400' : ''}`}>
             <ReactMarkdown 
                components={{
                  code: ({node, inline, className, children, ...props}: any) => {
                    if (inline) {
                      return (
                        <code 
                          className="bg-slate-100 dark:bg-slate-900/80 px-1.5 py-0.5 rounded-md text-pink-600 dark:text-pink-400 font-mono text-sm border border-slate-200 dark:border-slate-700/80" 
                          {...props}
                        >
                          {children}
                        </code>
                      );
                    }
                    return (
                      <code className="bg-transparent font-mono text-sm text-inherit" {...props}>
                        {children}
                      </code>
                    );
                  },
                  pre: ({node, ...props}) => (
                    <div className="overflow-x-auto my-4 rounded-xl border border-slate-200 dark:border-slate-700/80 bg-slate-50 dark:bg-slate-950 p-4 shadow-sm relative group">
                      <pre className="font-mono text-sm leading-relaxed text-slate-800 dark:text-slate-200 whitespace-pre-wrap" {...props} />
                    </div>
                  ),
                  ul: ({node, ...props}) => <ul className="list-disc list-outside ml-4 space-y-1" {...props} />,
                  ol: ({node, ...props}) => <ol className="list-decimal list-outside ml-4 space-y-1" {...props} />,
                  a: ({node, ...props}) => <a className="text-indigo-600 dark:text-indigo-400 hover:underline" target="_blank" rel="noopener noreferrer" {...props} />
                }}
             >
                {message.text}
             </ReactMarkdown>
          </div>

          {/* Collapsible Sources Section */}
          {!isUser && message.sources && message.sources.length > 0 && (
            <div className="mt-4">
              <button
                onClick={() => setIsSourcesExpanded(!isSourcesExpanded)}
                className="flex items-center gap-2 text-xs font-medium text-slate-600 dark:text-slate-400 hover:text-indigo-600 dark:hover:text-indigo-400 transition-colors"
              >
                <svg 
                  className={`w-4 h-4 transition-transform ${isSourcesExpanded ? 'rotate-90' : ''}`}
                  fill="none" 
                  stroke="currentColor" 
                  viewBox="0 0 24 24"
                >
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
                <span>
                  {isSourcesExpanded ? 'Hide' : 'Show'} Sources ({message.sources.length})
                </span>
              </button>

              {isSourcesExpanded && (
                <div className="mt-3 space-y-2 animate-fadeIn">
                  {message.sources.map((source, idx) => (
                    <div 
                      key={idx}
                      className="bg-slate-50 dark:bg-slate-900/50 border border-slate-200 dark:border-slate-700/50 rounded-lg p-3"
                    >
                      <div className="flex items-start justify-between gap-2 mb-2">
                        <div className="flex items-center gap-2 flex-1 min-w-0">
                          <span className="flex-shrink-0 w-5 h-5 rounded-full bg-indigo-100 dark:bg-indigo-900/30 text-indigo-600 dark:text-indigo-400 text-xs font-bold flex items-center justify-center">
                            {idx + 1}
                          </span>
                          <span className="text-xs font-medium text-slate-700 dark:text-slate-300 truncate" title={source.source}>
                            {source.source}
                          </span>
                        </div>
                        <div className="flex-shrink-0 flex items-center gap-1">
                          <div className="h-1.5 w-16 bg-slate-200 dark:bg-slate-700 rounded-full overflow-hidden">
                            <div 
                              className="h-full bg-gradient-to-r from-emerald-500 to-emerald-400 rounded-full transition-all"
                              style={{ width: `${source.score * 100}%` }}
                            />
                          </div>
                          <span className="text-[10px] font-semibold text-emerald-600 dark:text-emerald-400 min-w-[2.5rem] text-right">
                            {(source.score * 100).toFixed(0)}%
                          </span>
                        </div>
                      </div>
                      <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed line-clamp-2">
                        {source.content}
                      </p>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default ChatMessage;