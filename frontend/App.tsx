import React, { useState } from 'react';
import { ThemeProvider } from './context/ThemeContext';
import { Layout } from './components/Layout';
import { Home } from './pages/Home';
import { Ingest } from './pages/Ingest';
import { Chat } from './pages/Chat';
import { DocumentFile, Message, MessageRole, PageView } from './types';

const AppContent: React.FC = () => {
  const [activePage, setActivePage] = useState<PageView>('home');
  const [documents, setDocuments] = useState<DocumentFile[]>([]);
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 'welcome',
      role: MessageRole.MODEL,
      text: "Hello! I'm ThinkPilot, powered by the Multi-Source RAG Chatbot. I can analyze your documents, web pages, and YouTube videos. Head to the 'Ingest' tab to add content to the knowledge base!",
      timestamp: new Date()
    }
  ]);

  const addDocument = (doc: DocumentFile) => {
    setDocuments(prev => [...prev, doc]);
  };

  const removeDocument = (id: string) => {
    setDocuments(prev => prev.filter(d => d.id !== id));
  };

  const renderContent = () => {
    switch(activePage) {
      case 'home':
        return <Home onStart={() => setActivePage('ingest')} documentCount={documents.length} />;
      case 'ingest':
        return (
          <Ingest 
            documents={documents} 
            onAddDocument={addDocument} 
            onRemoveDocument={removeDocument}
            onComplete={() => setActivePage('chat')}
          />
        );
      case 'chat':
        return (
          <Chat 
            documents={documents} 
            messages={messages} 
            setMessages={setMessages} 
          />
        );
      default:
        return <Home onStart={() => setActivePage('ingest')} documentCount={documents.length} />;
    }
  };

  return (
    <Layout activePage={activePage} onNavigate={setActivePage}>
      {renderContent()}
    </Layout>
  );
};

const App: React.FC = () => (
  <ThemeProvider>
    <AppContent />
  </ThemeProvider>
);

export default App;