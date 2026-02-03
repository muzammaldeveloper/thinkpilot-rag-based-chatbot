import React from 'react';
import { Button, Card, GradientText } from '../components/Shared';
import { UploadIcon, MessageSquareIcon, ArrowRightIcon, DatabaseIcon } from '../components/Icons';

interface HomeProps {
  onStart: () => void;
  documentCount: number;
}

export const Home: React.FC<HomeProps> = ({ onStart, documentCount }) => {
  return (
    <div className="flex flex-col items-center justify-center py-12 md:py-24 text-center animate-fadeIn relative">
      <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-indigo-500/10 border border-indigo-500/20 text-indigo-600 dark:text-indigo-300 text-sm font-medium mb-8 backdrop-blur-sm">
        <span className="relative flex h-2 w-2">
          <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-indigo-400 opacity-75"></span>
          <span className="relative inline-flex rounded-full h-2 w-2 bg-indigo-500"></span>
        </span>
        Build by Muzammal
      </div>

      <h1 className="text-4xl md:text-6xl font-bold tracking-tight text-slate-900 dark:text-white mb-6 max-w-4xl transition-colors duration-300">
        Supercharge your research with <GradientText>ThinkPilot AI</GradientText>
      </h1>

      <p className="text-lg md:text-xl text-slate-600 dark:text-slate-400 mb-10 max-w-2xl leading-relaxed transition-colors duration-300">
        ThinkPilot acts as your second brain, transforming documents, web links, and videos into an intelligent, queryable knowledge base.
      </p>

      <div className="flex flex-col sm:flex-row gap-4 mb-16">
        <Button onClick={onStart} className="text-lg px-8 py-4">
          Launch Pilot
          <ArrowRightIcon size={20} />
        </Button>
        <Button variant="secondary" className="text-lg px-8 py-4">
          See How It Works
        </Button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 w-full max-w-5xl text-left">
        <Card className="p-6">
          <div className="w-12 h-12 rounded-lg bg-blue-500/10 flex items-center justify-center mb-4 text-blue-600 dark:text-blue-400">
            <UploadIcon size={24} />
          </div>
          <h3 className="text-xl font-semibold text-slate-900 dark:text-white mb-2">Multi-Source Ingest</h3>
          <p className="text-slate-600 dark:text-slate-400">Upload PDFs, text files, code, or provide URLs. We handle the processing pipeline for you.</p>
        </Card>

        <Card className="p-6">
          <div className="w-12 h-12 rounded-lg bg-purple-500/10 flex items-center justify-center mb-4 text-purple-600 dark:text-purple-400">
            <MessageSquareIcon size={24} />
          </div>
          <h3 className="text-xl font-semibold text-slate-900 dark:text-white mb-2">Contextual Chat</h3>
          <p className="text-slate-600 dark:text-slate-400">Engage in natural conversations with your data. The AI retrieves exact context for every answer.</p>
        </Card>

        <Card className="p-6">
          <div className="w-12 h-12 rounded-lg bg-emerald-500/10 flex items-center justify-center mb-4 text-emerald-600 dark:text-emerald-400">
            <DatabaseIcon size={24} />
          </div>
          <h3 className="text-xl font-semibold text-slate-900 dark:text-white mb-2">Secure & Private</h3>
          <p className="text-slate-600 dark:text-slate-400">Your data stays in your browser session. We prioritize security and data privacy above all.</p>
        </Card>
      </div>

      <div className="mt-20 pt-10 border-t border-slate-200 dark:border-white/5 w-full max-w-5xl flex flex-col md:flex-row justify-between items-center text-slate-500 text-sm">
        <p>© 2025 ThinkPilot AI. All rights reserved.</p>
        <div className="flex gap-6 mt-4 md:mt-0">
           <span className="hover:text-slate-800 dark:hover:text-slate-300 cursor-pointer">Privacy Policy</span>
           <span className="hover:text-slate-800 dark:hover:text-slate-300 cursor-pointer">Terms of Service</span>
           <span className="hover:text-slate-800 dark:hover:text-slate-300 cursor-pointer">Contact</span>
        </div>
      </div>
    </div>
  );
};