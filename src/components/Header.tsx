import React from 'react';
import { Sun, Moon, Sparkles, BookOpen } from 'lucide-react';

interface HeaderProps {
  activeTab: 'predictor' | 'simulator' | 'battle' | 'diagnostics' | 'benchmarks';
  setActiveTab: (tab: 'predictor' | 'simulator' | 'battle' | 'diagnostics' | 'benchmarks') => void;
  isDark: boolean;
  toggleTheme: () => void;
  onRunPredictor: () => void;
  isEvaluatingAi: boolean;
}

export const Header: React.FC<HeaderProps> = ({
  activeTab,
  setActiveTab,
  isDark,
  toggleTheme,
  onRunPredictor,
  isEvaluatingAi,
}) => {
  return (
    <header className="sticky top-0 z-40 w-full border-b border-neutral-200 dark:border-neutral-800 bg-white/90 dark:bg-neutral-950/90 backdrop-blur-md transition-colors">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between gap-8">
        {/* Zone 1: Single text element wordmark */}
        <div 
          onClick={() => setActiveTab('predictor')}
          className="flex items-center gap-3 shrink-0 cursor-pointer"
        >
          <div className="w-8 h-8 rounded-lg bg-neutral-900 dark:bg-neutral-100 text-white dark:text-neutral-950 flex items-center justify-center font-bold text-base shadow-sm">
            <BookOpen className="w-4 h-4" />
          </div>
          <span className="text-lg font-bold tracking-tight text-neutral-900 dark:text-neutral-50 whitespace-nowrap">
            FolioPredict
          </span>
        </div>

        {/* Zone 2: 5 clean single-line text navigation links */}
        <nav className="hidden md:flex items-center gap-6 text-sm font-medium text-neutral-600 dark:text-neutral-400">
          <button
            onClick={() => setActiveTab('predictor')}
            className={`whitespace-nowrap shrink-0 transition-colors py-1 ${
              activeTab === 'predictor'
                ? 'text-neutral-950 dark:text-white font-semibold border-b-2 border-neutral-950 dark:border-white'
                : 'hover:text-neutral-900 dark:hover:text-neutral-200'
            }`}
          >
            ML Predictor
          </button>

          <button
            onClick={() => setActiveTab('simulator')}
            className={`whitespace-nowrap shrink-0 transition-colors py-1 ${
              activeTab === 'simulator'
                ? 'text-neutral-950 dark:text-white font-semibold border-b-2 border-neutral-950 dark:border-white'
                : 'hover:text-neutral-900 dark:hover:text-neutral-200'
            }`}
          >
            What-If Simulator
          </button>

          <button
            onClick={() => setActiveTab('battle')}
            className={`whitespace-nowrap shrink-0 transition-colors py-1 ${
              activeTab === 'battle'
                ? 'text-neutral-950 dark:text-white font-semibold border-b-2 border-neutral-950 dark:border-white'
                : 'hover:text-neutral-900 dark:hover:text-neutral-200'
            }`}
          >
            A/B Book Battle
          </button>

          <button
            onClick={() => setActiveTab('benchmarks')}
            className={`whitespace-nowrap shrink-0 transition-colors py-1 ${
              activeTab === 'benchmarks'
                ? 'text-neutral-950 dark:text-white font-semibold border-b-2 border-neutral-950 dark:border-white'
                : 'hover:text-neutral-900 dark:hover:text-neutral-200'
            }`}
          >
            Benchmark Catalog
          </button>

          <button
            onClick={() => setActiveTab('diagnostics')}
            className={`whitespace-nowrap shrink-0 transition-colors py-1 ${
              activeTab === 'diagnostics'
                ? 'text-neutral-950 dark:text-white font-semibold border-b-2 border-neutral-950 dark:border-white'
                : 'hover:text-neutral-900 dark:hover:text-neutral-200'
            }`}
          >
            Model Diagnostics
          </button>
        </nav>

        {/* Zone 3: Theme toggle + primary CTA */}
        <div className="flex items-center gap-2.5 shrink-0">
          <button
            onClick={toggleTheme}
            aria-label="Toggle color theme"
            className="p-2 rounded-lg text-neutral-600 dark:text-neutral-400 hover:text-neutral-900 dark:hover:text-neutral-100 hover:bg-neutral-100 dark:hover:bg-neutral-900 transition-colors cursor-pointer"
          >
            {isDark ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
          </button>

          <button
            onClick={onRunPredictor}
            disabled={isEvaluatingAi}
            className="px-3.5 py-1.5 text-xs font-semibold text-white bg-neutral-900 dark:bg-white dark:text-neutral-900 rounded-lg hover:bg-neutral-800 dark:hover:bg-neutral-100 transition-colors flex items-center gap-1.5 shadow-sm whitespace-nowrap shrink-0 cursor-pointer"
          >
            <Sparkles className="w-3.5 h-3.5" />
            <span className="hidden sm:inline">Recalculate ML</span>
          </button>
        </div>
      </div>
    </header>
  );
};
