import React, { useState } from 'react';
import { PageView } from '../types';
import { HomeIcon, DatabaseIcon, MessageSquareIcon, SunIcon, MoonIcon, MenuIcon } from './Icons';
import { useTheme } from '../context/ThemeContext';

interface LayoutProps {
  children: React.ReactNode;
  activePage: PageView;
  onNavigate: (page: PageView) => void;
}

const NavItem: React.FC<{ 
  icon: React.ReactNode; 
  label: string; 
  isActive: boolean; 
  onClick: () => void;
  className?: string;
}> = ({ icon, label, isActive, onClick, className = "" }) => (
  <button 
    onClick={onClick}
    className={`
      flex items-center gap-2 px-4 py-2 rounded-lg transition-all
      ${isActive 
        ? 'bg-indigo-50 dark:bg-indigo-500/10 text-indigo-600 dark:text-indigo-400 ring-1 ring-indigo-500/20' 
        : 'text-slate-500 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200 hover:bg-slate-100 dark:hover:bg-white/5'}
      ${className}
    `}
  >
    {icon}
    <span className="font-medium">{label}</span>
  </button>
);

export const Layout: React.FC<LayoutProps> = ({ children, activePage, onNavigate }) => {
  const { theme, toggleTheme } = useTheme();
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  const handleMobileNav = (page: PageView) => {
    onNavigate(page);
    setIsMobileMenuOpen(false);
  };

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-950 text-slate-900 dark:text-slate-200 font-sans selection:bg-indigo-500/30 transition-colors duration-300 relative z-0 flex flex-col">
      {/* Enhanced Background Gradients */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none -z-10">
        {/* Top Right - Blue/Indigo */}
        <div className="absolute -top-[30%] -right-[10%] w-[70%] h-[70%] bg-gradient-to-br from-blue-200/40 via-indigo-200/40 to-transparent dark:from-blue-900/20 dark:via-indigo-900/20 dark:to-transparent rounded-full blur-[100px] transition-colors duration-700 animate-pulse-slow"></div>
        
        {/* Bottom Left - Purple/Pink */}
        <div className="absolute -bottom-[30%] -left-[10%] w-[70%] h-[70%] bg-gradient-to-tr from-purple-200/40 via-pink-200/40 to-transparent dark:from-purple-900/20 dark:via-pink-900/20 dark:to-transparent rounded-full blur-[100px] transition-colors duration-700 animate-pulse-slow" style={{ animationDelay: '1s' }}></div>
        
        {/* Center Accent - Subtle Cyan */}
        <div className="absolute top-[20%] left-[20%] w-[50%] h-[50%] bg-cyan-100/30 dark:bg-cyan-900/10 rounded-full blur-[120px] mix-blend-multiply dark:mix-blend-screen transition-colors duration-700"></div>
      </div>

      {/* Navbar */}
      <nav className="fixed top-0 left-0 right-0 h-16 border-b border-slate-200/60 dark:border-white/5 bg-white/70 dark:bg-slate-950/70 backdrop-blur-xl z-50 transition-colors duration-300">
        <div className="max-w-7xl mx-auto px-4 h-full flex items-center justify-between">
          <div 
            className="flex items-center gap-3 cursor-pointer group" 
            onClick={() => onNavigate('home')}
          >
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-600 to-purple-600 flex items-center justify-center shadow-lg shadow-indigo-500/20 group-hover:shadow-indigo-500/40 transition-shadow">
              <DatabaseIcon className="text-white" size={18} />
            </div>
            <span className="text-lg font-bold bg-clip-text text-transparent bg-gradient-to-r from-slate-900 to-slate-600 dark:from-white dark:to-slate-300">
              ThinkPilot
            </span>
          </div>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center gap-2">
            <NavItem 
              icon={<HomeIcon size={18} />} 
              label="Home" 
              isActive={activePage === 'home'} 
              onClick={() => onNavigate('home')} 
            />
            <NavItem 
              icon={<DatabaseIcon size={18} />} 
              label="Ingest" 
              isActive={activePage === 'ingest'} 
              onClick={() => onNavigate('ingest')} 
            />
            <NavItem 
              icon={<MessageSquareIcon size={18} />} 
              label="Chat" 
              isActive={activePage === 'chat'} 
              onClick={() => onNavigate('chat')} 
            />
          </div>

          <div className="flex items-center gap-3">
             <div className="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-full bg-slate-100/50 dark:bg-slate-900/50 border border-slate-200 dark:border-slate-800 transition-colors">
                <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></div>
                <span className="text-xs font-mono text-slate-600 dark:text-slate-400">System Ready</span>
             </div>
             
             <button
               onClick={toggleTheme}
               className="p-2 rounded-full text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all active:scale-95"
               title="Toggle Theme"
             >
               {theme === 'light' ? <MoonIcon size={20} /> : <SunIcon size={20} />}
             </button>

             {/* Mobile Menu Button */}
             <button
                className="md:hidden p-2 text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 rounded-lg"
                onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
             >
                <MenuIcon size={24} />
             </button>
          </div>
        </div>
      </nav>

      {/* Mobile Menu Overlay */}
      {isMobileMenuOpen && (
        <div className="md:hidden fixed inset-0 top-16 bg-slate-50 dark:bg-slate-950 z-40 p-4 animate-fadeIn">
          <div className="flex flex-col gap-2">
            <NavItem 
              icon={<HomeIcon size={18} />} 
              label="Home" 
              isActive={activePage === 'home'} 
              onClick={() => handleMobileNav('home')}
              className="w-full justify-start p-4" 
            />
            <NavItem 
              icon={<DatabaseIcon size={18} />} 
              label="Ingest" 
              isActive={activePage === 'ingest'} 
              onClick={() => handleMobileNav('ingest')}
              className="w-full justify-start p-4" 
            />
            <NavItem 
              icon={<MessageSquareIcon size={18} />} 
              label="Chat" 
              isActive={activePage === 'chat'} 
              onClick={() => handleMobileNav('chat')}
              className="w-full justify-start p-4" 
            />
          </div>
        </div>
      )}

      {/* Main Content */}
      <main className="pt-20 px-4 max-w-7xl mx-auto w-full flex-1 flex flex-col">
        {children}
      </main>
    </div>
  );
};