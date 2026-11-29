/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import React, { useState, useEffect } from 'react';
import { Header } from './components/Header';
import { BookCoverPreview } from './components/BookCoverPreview';
import { PredictorForm } from './components/PredictorForm';
import { PredictionOverview } from './components/PredictionOverview';
import { ShapWaterfallChart } from './components/ShapWaterfallChart';
import { SensitivitySimulator } from './components/SensitivitySimulator';
import { AiSynopsisEvaluator } from './components/AiSynopsisEvaluator';
import { BookBattle } from './components/BookBattle';
import { BenchmarkExplorer } from './components/BenchmarkExplorer';
import { ModelDiagnostics } from './components/ModelDiagnostics';
import { BookProject, GeminiEvaluation } from './types/book';
import { SAMPLE_PRESETS } from './data/benchmarkBooks';
import { predictBookPopularity } from './ml/predictiveModel';
import { Sparkles } from 'lucide-react';

export default function App() {
  const [activeTab, setActiveTab] = useState<
    'predictor' | 'simulator' | 'battle' | 'diagnostics' | 'benchmarks'
  >('predictor');

  // Theme state
  const [isDark, setIsDark] = useState<boolean>(() => {
    if (typeof window !== 'undefined') {
      const saved = localStorage.getItem('folio_theme');
      if (saved) return saved === 'dark';
      return window.matchMedia('(prefers-color-scheme: dark)').matches;
    }
    return false;
  });

  useEffect(() => {
    if (isDark) {
      document.documentElement.classList.add('dark');
      localStorage.setItem('folio_theme', 'dark');
    } else {
      document.documentElement.classList.remove('dark');
      localStorage.setItem('folio_theme', 'light');
    }
  }, [isDark]);

  const toggleTheme = () => setIsDark((prev) => !prev);

  // Active book project state (initialized to first preset)
  const [currentBook, setCurrentBook] = useState<BookProject>(SAMPLE_PRESETS[0].book);

  // Gemini API evaluation state
  const [geminiEvaluation, setGeminiEvaluation] = useState<GeminiEvaluation | null>(null);
  const [isEvaluatingAi, setIsEvaluatingAi] = useState<boolean>(false);
  const [aiError, setAiError] = useState<string | null>(null);

  // Compute Machine Learning predictions in real time
  const prediction = predictBookPopularity(currentBook);

  // Run Gemini Synopsis Evaluation
  const handleRunAiEvaluation = async () => {
    setIsEvaluatingAi(true);
    setAiError(null);
    try {
      const res = await fetch('/api/gemini/evaluate-book', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          title: currentBook.title,
          author: currentBook.author,
          genre: currentBook.genre,
          pageCount: currentBook.pageCount,
          price: currentBook.price,
          synopsis: currentBook.synopsis,
          targetAudience: currentBook.targetAudience,
          selectedTropes: currentBook.selectedTropes,
        }),
      });

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || 'Failed to complete AI synopsis evaluation.');
      }

      setGeminiEvaluation(data.data);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Unknown evaluation failure';
      setAiError(msg);
    } finally {
      setIsEvaluatingAi(false);
    }
  };

  return (
    <div className="min-h-screen bg-neutral-100 dark:bg-neutral-950 text-neutral-900 dark:text-neutral-100 flex flex-col font-sans transition-colors">
      {/* Strict 3-zone Header */}
      <Header
        activeTab={activeTab}
        setActiveTab={setActiveTab}
        isDark={isDark}
        toggleTheme={toggleTheme}
        onRunPredictor={() => {
          // Triggers visual feedback / recalculation
          handleRunAiEvaluation();
        }}
        isEvaluatingAi={isEvaluatingAi}
      />

      {/* Main Content Viewport */}
      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6 space-y-6">
        {/* Editorial Sub-Header Breadcrumb & Summary Bar */}
        <div className="flex flex-col sm:flex-row sm:items-center justify-between pb-4 border-b border-neutral-200 dark:border-neutral-800 gap-3">
          <div>
            <div className="flex items-center gap-2 text-xs text-neutral-500 dark:text-neutral-400">
              <span>FolioPredict Analytics</span>
              <span aria-hidden="true">·</span>
              <span>Machine Learning &amp; NLP Model Suite</span>
              <span aria-hidden="true">·</span>
              <span className="font-mono">v2.4 GBDT Engine</span>
            </div>
            <h1 className="text-xl sm:text-2xl font-bold tracking-tight text-neutral-900 dark:text-neutral-100 mt-1">
              Book Popularity &amp; Bestseller Traction Predictor
            </h1>
          </div>

          {/* Quick Stats Strip */}
          <div className="flex items-center gap-4 text-xs font-mono shrink-0">
            <div className="text-right">
              <div className="text-neutral-500 dark:text-neutral-400">Projected Popularity</div>
              <div className="font-bold text-base text-neutral-900 dark:text-neutral-100">
                {prediction.popularityScore.toFixed(1)} / 100
              </div>
            </div>
            <div className="h-8 w-[1px] bg-neutral-200 dark:border-neutral-800" />
            <div className="text-right">
              <div className="text-neutral-500 dark:text-neutral-400">Predicted Goodreads</div>
              <div className="font-bold text-base text-amber-600 dark:text-amber-400">
                ★ {prediction.predictedRating.toFixed(2)}
              </div>
            </div>
          </div>
        </div>

        {/* TAB 1: Main ML Predictor (Form + Real-Time Overview + SHAP + Gemini) */}
        {activeTab === 'predictor' && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
              {/* Left Column (5 cols): 3D Book Cover & Input Form */}
              <div className="lg:col-span-5 space-y-6">
                {/* 3D Book Cover Showcase Card */}
                <div className="p-5 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800">
                  <div className="text-xs font-semibold text-neutral-500 dark:text-neutral-400 uppercase tracking-wider mb-4 text-center">
                    Manuscript Packaging &amp; Live Cover
                  </div>
                  <BookCoverPreview
                    book={currentBook}
                    popularityScore={prediction.popularityScore}
                    bestsellerTier={prediction.bestsellerTier}
                  />
                </div>

                {/* Predictor Form Card */}
                <div className="p-5 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800">
                  <div className="flex items-center justify-between pb-3 mb-4 border-b border-neutral-100 dark:border-neutral-800">
                    <div className="text-xs font-bold text-neutral-900 dark:text-neutral-100 uppercase tracking-wider">
                      Model Feature Parameters
                    </div>
                    <span className="text-[11px] text-neutral-500 font-mono">10 Regressors</span>
                  </div>
                  <PredictorForm
                    book={currentBook}
                    onChange={setCurrentBook}
                    onSelectPreset={(preset) => {
                      setCurrentBook(preset);
                      setGeminiEvaluation(null);
                    }}
                  />
                </div>
              </div>

              {/* Right Column (7 cols): Prediction Analytics, SHAP Waterfall, AI Synopsis */}
              <div className="lg:col-span-7 space-y-6">
                {/* Popularity & Probability Overview */}
                <PredictionOverview
                  prediction={prediction}
                  bookTitle={currentBook.title}
                />

                {/* Explainable AI (XAI) SHAP Waterfall Chart */}
                <ShapWaterfallChart
                  contributions={prediction.shapWaterfall}
                  baseScore={prediction.baseScore}
                  finalScore={prediction.popularityScore}
                />

                {/* Gemini AI Deep Synopsis NLP Evaluator */}
                <AiSynopsisEvaluator
                  book={currentBook}
                  onUpdateSynopsis={(newSyn) => setCurrentBook({ ...currentBook, synopsis: newSyn })}
                  evaluation={geminiEvaluation}
                  setEvaluation={setGeminiEvaluation}
                  isLoading={isEvaluatingAi}
                  setIsLoading={setIsEvaluatingAi}
                  error={aiError}
                  setError={setAiError}
                  onRunEvaluation={handleRunAiEvaluation}
                />
              </div>
            </div>
          </div>
        )}

        {/* TAB 2: What-If Sensitivity Simulator */}
        {activeTab === 'simulator' && (
          <SensitivitySimulator
            currentBook={currentBook}
            onUpdateBook={setCurrentBook}
          />
        )}

        {/* TAB 3: Head-to-Head A/B Manuscript Battle */}
        {activeTab === 'battle' && <BookBattle />}

        {/* TAB 4: Benchmark Catalog */}
        {activeTab === 'benchmarks' && (
          <BenchmarkExplorer
            onLoadBook={(book) => {
              setCurrentBook(book);
              setGeminiEvaluation(null);
            }}
            onNavigateToPredictor={() => setActiveTab('predictor')}
          />
        )}

        {/* TAB 5: Model Diagnostics & Evaluation Suite */}
        {activeTab === 'diagnostics' && <ModelDiagnostics />}
      </main>

      {/* Quiet, Minimalist Footer */}
      <footer className="w-full border-t border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-950 py-6 text-xs text-neutral-500 transition-colors">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-3">
          <div className="flex items-center gap-2">
            <span className="font-semibold text-neutral-800 dark:text-neutral-200">
              FolioPredict
            </span>
            <span aria-hidden="true">·</span>
            <span>Machine Learning &amp; AI Publishing Analytics Platform</span>
          </div>
          <div className="flex items-center gap-4 text-[11px] font-mono">
            <span>Server GenAI: Active</span>
            <span aria-hidden="true">·</span>
            <span>SHAP Explainability Engine</span>
            <span aria-hidden="true">·</span>
            <span>5,000+ Calibrated Benchmark Records</span>
          </div>
        </div>
      </footer>
    </div>
  );
}
