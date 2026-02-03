import React, { useState, useEffect } from 'react';

const API_BASE_URL = 'http://localhost:5000';

interface BackendStatusProps {
  className?: string;
  showOnlineStatus?: boolean; // Only show when offline by default
}

export const BackendStatus: React.FC<BackendStatusProps> = ({ 
  className = '', 
  showOnlineStatus = false 
}) => {
  const [status, setStatus] = useState<'checking' | 'online' | 'offline'>('checking');
  const [details, setDetails] = useState<string>('');

  const checkBackend = async () => {
    try {
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 5000);
      
      const response = await fetch(`${API_BASE_URL}/health`, { 
        method: 'GET',
        mode: 'cors',
        signal: controller.signal
      });
      
      clearTimeout(timeoutId);
      
      if (response.ok) {
        const data = await response.json();
        if (data.success || data.status === 'healthy') {
          setStatus('online');
          setDetails('Backend connected');
          return;
        }
      }
      
      setStatus('offline');
      setDetails(`HTTP ${response.status}`);
    } catch (error: any) {
      // Only set offline if it's a real error, not just CORS (which might still work)
      if (error.name === 'AbortError') {
        setStatus('offline');
        setDetails('Connection timeout');
      } else if (error.message?.includes('Failed to fetch')) {
        // This might be CORS or network issue - don't show error if uploads work
        setStatus('offline');
        setDetails('Cannot verify connection (may still work)');
      } else {
        setStatus('offline');
        setDetails('Connection error');
      }
      console.debug('Backend health check failed:', error);
    }
  };

  useEffect(() => {
    checkBackend();
    const interval = setInterval(checkBackend, 30000); // Check every 30 seconds
    return () => clearInterval(interval);
  }, []);

  // Don't show anything while initially checking
  if (status === 'checking') {
    return null;
  }

  // Only show online status if explicitly requested
  if (status === 'online') {
    if (!showOnlineStatus) return null;
    
    return (
      <div className={`flex items-center gap-2 text-xs ${className}`}>
        <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
        <span className="text-green-600 dark:text-green-400">Backend Online</span>
      </div>
    );
  }

  // Always show offline status as it's important
  return (
    <div className={`${className}`}>
      <div className="flex items-center gap-2 text-xs bg-yellow-50 dark:bg-yellow-900/20 border border-yellow-200 dark:border-yellow-800 rounded-lg px-3 py-2">
        <div className="w-2 h-2 bg-yellow-500 rounded-full"></div>
        <div className="flex-1">
          <div className="text-yellow-700 dark:text-yellow-300 font-medium">Cannot Verify Backend</div>
          <div className="text-yellow-600 dark:text-yellow-400 text-[10px]">If uploads work, ignore this message</div>
        </div>
        <button 
          onClick={checkBackend}
          className="text-yellow-600 dark:text-yellow-400 hover:text-yellow-800 dark:hover:text-yellow-200 text-xs underline"
        >
          Retry
        </button>
      </div>
    </div>
  );
};
