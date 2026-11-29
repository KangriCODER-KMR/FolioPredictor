import React, { useState } from 'react';
import {
  Sparkles,
  BookOpen,
  Users,
  Compass,
  Check,
  AlertTriangle,
  RefreshCw,
  Copy,
  Layers,
} from 'lucide-react';
import { BookProject, GeminiEvaluation, BlurbVariation } from '../types/book';

interface AiSynopsisEvaluatorProps {
  book: BookProject;
  onUpdateSynopsis: (newSynopsis: string) => void;
  evaluation: GeminiEvaluation | null;
  setEvaluation: (evalData: GeminiEvaluation | null) => void;
  isLoading: boolean;
  setIsLoading: (loading: boolean) => void;
  error: string | null;
  setError: (err: string | null) => void;
  onRunEvaluation: () => void;
}

export const AiSynopsisEvaluator: React.FC<AiSynopsisEvaluatorProps> = ({
  book,
  onUpdateSynopsis,
  evaluation,
  setEvaluation,
  isLoading,
  setIsLoading,
  error,
  setError,
  onRunEvaluation,
}) => {
  const [activeSubTab, setActiveSubTab] = useState<'nlp' | 'blurb-ab'>('nlp');
  const [blurbVariations, setBlurbVariations] = useState<BlurbVariation[]>([]);
  const [isGeneratingBlurbs, setIsGeneratingBlurbs] = useState(false);
  const [blurbError, setBlurbError] = useState<string | null>(null);
  const [appliedBlurbIndex, setAppliedBlurbIndex] = useState<number | null>(null);

  const handleGenerateBlurbs = async () => {
    setIsGeneratingBlurbs(true);
    setBlurbError(null);
    try {
      const res = await fetch('/api/gemini/optimize-blurb', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          title: book.title,
          genre: book.genre,
          currentSynopsis: book.synopsis,
        }),
      });

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || 'Failed to generate blurb variations.');
      }

      setBlurbVariations(data.variations || []);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Error generating blurbs';
      setBlurbError(msg);
    } finally {
      setIsGeneratingBlurbs(false);
    }
  };

  const handleApplyBlurb = (text: string, idx: number) => {
    onUpdateSynopsis(text);
    setAppliedBlurbIndex(idx);
    setTimeout(() => setAppliedBlurbIndex(null), 2500);
  };

  return (
    <div className="p-6 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800 space-y-6">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between pb-4 border-b border-neutral-100 dark:border-neutral-800 gap-3">
        <div>
          <div className="flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-neutral-800 dark:text-neutral-200" />
            <h3 className="text-sm font-bold text-neutral-900 dark:text-neutral-100">
              Gemini AI Synopsis &amp; Market Intelligence
            </h3>
          </div>
          <p className="text-xs text-neutral-500 dark:text-neutral-400 mt-0.5">
            Deep natural language processing of hook tension, comparable titles, and reader demographics.
          </p>
        </div>

        {/* Sub-tab Switcher & Run Button */}
        <div className="flex items-center gap-2">
          <div className="flex items-center gap-1 p-1 bg-neutral-100 dark:bg-neutral-800 rounded-lg text-xs font-medium">
            <button
              onClick={() => setActiveSubTab('nlp')}
              className={`px-3 py-1.5 rounded-md transition-colors whitespace-nowrap ${
                activeSubTab === 'nlp'
                  ? 'bg-white dark:bg-neutral-700 text-neutral-900 dark:text-white shadow-xs'
                  : 'text-neutral-600 dark:text-neutral-400 hover:text-neutral-900'
              }`}
            >
              NLP Evaluation
            </button>
            <button
              onClick={() => setActiveSubTab('blurb-ab')}
              className={`px-3 py-1.5 rounded-md transition-colors whitespace-nowrap ${
                activeSubTab === 'blurb-ab'
                  ? 'bg-white dark:bg-neutral-700 text-neutral-900 dark:text-white shadow-xs'
                  : 'text-neutral-600 dark:text-neutral-400 hover:text-neutral-900'
              }`}
            >
              A/B Blurb Optimizer
            </button>
          </div>

          <button
            onClick={onRunEvaluation}
            disabled={isLoading}
            className="px-3 py-1.5 text-xs font-semibold text-white bg-neutral-900 dark:bg-white dark:text-neutral-900 rounded-lg hover:bg-neutral-800 dark:hover:bg-neutral-100 transition-colors flex items-center gap-1.5 disabled:opacity-50"
          >
            {isLoading ? (
              <>
                <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                <span>Analyzing NLP...</span>
              </>
            ) : (
              <>
                <Sparkles className="w-3.5 h-3.5" />
                <span>Evaluate Synopsis</span>
              </>
            )}
          </button>
        </div>
      </div>

      {/* Error state */}
      {error && (
        <div className="p-3.5 bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-900/50 rounded-lg text-xs text-rose-800 dark:text-rose-200 flex items-start gap-2.5">
          <AlertTriangle className="w-4 h-4 text-rose-600 shrink-0 mt-0.5" />
          <div>
            <span className="font-semibold">Analysis Notice:</span> {error}
          </div>
        </div>
      )}

      {/* SUB-TAB 1: NLP Evaluation Output */}
      {activeSubTab === 'nlp' && (
        <>
          {isLoading && (
            <div className="py-12 flex flex-col items-center justify-center text-center space-y-3">
              <RefreshCw className="w-8 h-8 text-neutral-400 animate-spin" />
              <p className="text-sm font-semibold text-neutral-700 dark:text-neutral-300">
                Parsing premise syntax, conflict vector, and publishing comp database...
              </p>
              <p className="text-xs text-neutral-500 font-mono">
                Model: gemini-4-hydrogen · Server-Side GenAI
              </p>
            </div>
          )}

          {!isLoading && !evaluation && !error && (
            <div className="py-10 text-center border-2 border-dashed border-neutral-200 dark:border-neutral-800 rounded-xl p-6">
              <BookOpen className="w-10 h-10 text-neutral-300 dark:text-neutral-600 mx-auto mb-2" />
              <h4 className="text-sm font-semibold text-neutral-800 dark:text-neutral-200">
                No Synopsis Evaluation Run Yet
              </h4>
              <p className="text-xs text-neutral-500 dark:text-neutral-400 max-w-md mx-auto mt-1 mb-4">
                Click "Evaluate Synopsis" to analyze your premise, estimate hook tension, uncover comparable bestsellers, and identify target demographics.
              </p>
              <button
                onClick={onRunEvaluation}
                className="px-4 py-2 text-xs font-semibold text-white bg-neutral-900 dark:bg-white dark:text-neutral-900 rounded-lg hover:bg-neutral-800 dark:hover:bg-neutral-100 transition-colors inline-flex items-center gap-1.5"
              >
                <Sparkles className="w-3.5 h-3.5" />
                <span>Run NLP Analysis</span>
              </button>
            </div>
          )}

          {!isLoading && evaluation && (
            <div className="space-y-6">
              {/* Dual Metric Scores: Hook Strength & Market Alignment */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div className="p-4 bg-neutral-50 dark:bg-neutral-800/40 rounded-xl border border-neutral-200/60 dark:border-neutral-800">
                  <div className="flex items-center justify-between text-xs mb-1">
                    <span className="font-semibold text-neutral-500 uppercase tracking-wider">
                      Narrative Hook Strength
                    </span>
                    <span className="font-mono font-bold text-neutral-900 dark:text-neutral-100 text-sm">
                      {evaluation.hookStrengthScore} / 100
                    </span>
                  </div>
                  <div className="w-full bg-neutral-200 dark:bg-neutral-700 h-2 rounded-full overflow-hidden mb-2">
                    <div
                      className="bg-purple-600 h-2 rounded-full transition-all duration-500"
                      style={{ width: `${evaluation.hookStrengthScore}%` }}
                    />
                  </div>
                  <p className="text-xs text-neutral-600 dark:text-neutral-400 leading-relaxed">
                    {evaluation.hookAnalysis}
                  </p>
                </div>

                <div className="p-4 bg-neutral-50 dark:bg-neutral-800/40 rounded-xl border border-neutral-200/60 dark:border-neutral-800">
                  <div className="flex items-center justify-between text-xs mb-1">
                    <span className="font-semibold text-neutral-500 uppercase tracking-wider">
                      Market Appetite Alignment
                    </span>
                    <span className="font-mono font-bold text-neutral-900 dark:text-neutral-100 text-sm">
                      {evaluation.marketAlignmentScore} / 100
                    </span>
                  </div>
                  <div className="w-full bg-neutral-200 dark:bg-neutral-700 h-2 rounded-full overflow-hidden mb-2">
                    <div
                      className="bg-emerald-600 h-2 rounded-full transition-all duration-500"
                      style={{ width: `${evaluation.marketAlignmentScore}%` }}
                    />
                  </div>
                  <div className="text-xs text-neutral-600 dark:text-neutral-400">
                    <span className="font-semibold text-neutral-800 dark:text-neutral-200">
                      Tonal Impression:
                    </span>{' '}
                    {evaluation.sentimentTone}
                  </div>
                </div>
              </div>

              {/* Comparable Titles ("Comp Titles") */}
              <div>
                <h4 className="text-xs font-semibold text-neutral-500 dark:text-neutral-400 uppercase tracking-wider mb-3">
                  Comparative Published Titles ("Comp Titles")
                </h4>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
                  {evaluation.comparableTitles.map((comp, idx) => (
                    <div
                      key={idx}
                      className="p-3.5 bg-neutral-50 dark:bg-neutral-800/40 rounded-lg border border-neutral-200/60 dark:border-neutral-800 flex flex-col justify-between"
                    >
                      <div>
                        <div className="text-sm font-bold text-neutral-900 dark:text-neutral-100">
                          {comp.title}
                        </div>
                        <div className="text-xs text-neutral-500 dark:text-neutral-400 mb-2">
                          by {comp.author}
                        </div>
                      </div>
                      <p className="text-xs text-neutral-600 dark:text-neutral-300 leading-relaxed border-t border-neutral-200/50 dark:border-neutral-700/50 pt-2">
                        {comp.similarityReason}
                      </p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Reader Demographics & Virality */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="p-4 bg-neutral-50 dark:bg-neutral-800/40 rounded-xl border border-neutral-200/60 dark:border-neutral-800">
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-neutral-500 uppercase tracking-wider mb-3">
                    <Users className="w-3.5 h-3.5 text-neutral-700 dark:text-neutral-300" />
                    <span>Audience Demographic Affinity</span>
                  </div>

                  <div className="space-y-2 text-xs">
                    <div>
                      <div className="flex justify-between mb-0.5">
                        <span className="text-neutral-700 dark:text-neutral-300">BookTok / Gen-Z</span>
                        <span className="font-mono">{evaluation.demographicBreakdown.bookTokGenZ}%</span>
                      </div>
                      <div className="w-full bg-neutral-200 dark:bg-neutral-700 h-1.5 rounded-full overflow-hidden">
                        <div
                          className="bg-orange-500 h-1.5 rounded-full"
                          style={{ width: `${evaluation.demographicBreakdown.bookTokGenZ}%` }}
                        />
                      </div>
                    </div>

                    <div>
                      <div className="flex justify-between mb-0.5">
                        <span className="text-neutral-700 dark:text-neutral-300">Book Club / Millennials</span>
                        <span className="font-mono">{evaluation.demographicBreakdown.bookClubMillennials}%</span>
                      </div>
                      <div className="w-full bg-neutral-200 dark:bg-neutral-700 h-1.5 rounded-full overflow-hidden">
                        <div
                          className="bg-blue-500 h-1.5 rounded-full"
                          style={{ width: `${evaluation.demographicBreakdown.bookClubMillennials}%` }}
                        />
                      </div>
                    </div>

                    <div>
                      <div className="flex justify-between mb-0.5">
                        <span className="text-neutral-700 dark:text-neutral-300">Hardcore Genre Purists</span>
                        <span className="font-mono">{evaluation.demographicBreakdown.genrePurists}%</span>
                      </div>
                      <div className="w-full bg-neutral-200 dark:bg-neutral-700 h-1.5 rounded-full overflow-hidden">
                        <div
                          className="bg-purple-500 h-1.5 rounded-full"
                          style={{ width: `${evaluation.demographicBreakdown.genrePurists}%` }}
                        />
                      </div>
                    </div>

                    <div>
                      <div className="flex justify-between mb-0.5">
                        <span className="text-neutral-700 dark:text-neutral-300">Casual Commercial Fiction</span>
                        <span className="font-mono">{evaluation.demographicBreakdown.casualMainstream}%</span>
                      </div>
                      <div className="w-full bg-neutral-200 dark:bg-neutral-700 h-1.5 rounded-full overflow-hidden">
                        <div
                          className="bg-emerald-500 h-1.5 rounded-full"
                          style={{ width: `${evaluation.demographicBreakdown.casualMainstream}%` }}
                        />
                      </div>
                    </div>
                  </div>
                </div>

                <div className="p-4 bg-neutral-50 dark:bg-neutral-800/40 rounded-xl border border-neutral-200/60 dark:border-neutral-800 flex flex-col justify-between">
                  <div>
                    <div className="flex items-center gap-1.5 text-xs font-semibold text-neutral-500 uppercase tracking-wider mb-2">
                      <Compass className="w-3.5 h-3.5 text-neutral-700 dark:text-neutral-300" />
                      <span>Viral Hook &amp; BookTok Angle</span>
                    </div>
                    <p className="text-xs text-neutral-600 dark:text-neutral-300 leading-relaxed">
                      {evaluation.viralPotentialAssessment}
                    </p>
                  </div>

                  <div className="mt-3 pt-3 border-t border-neutral-200/50 dark:border-neutral-700/50 text-[11px] text-neutral-500">
                    Calculated via semantic trope density &amp; quote shareability index.
                  </div>
                </div>
              </div>

              {/* Actionable Editorial Recommendations */}
              <div>
                <h4 className="text-xs font-semibold text-neutral-500 dark:text-neutral-400 uppercase tracking-wider mb-3">
                  Data-Backed Editorial Optimization Actions
                </h4>
                <div className="space-y-2.5">
                  {evaluation.actionableRecommendations.map((rec, i) => (
                    <div
                      key={i}
                      className="p-3 bg-neutral-50 dark:bg-neutral-800/40 rounded-lg border border-neutral-200/60 dark:border-neutral-800 flex items-start justify-between gap-3 text-xs"
                    >
                      <div>
                        <span className="font-bold text-neutral-900 dark:text-neutral-100">
                          {rec.category}:
                        </span>{' '}
                        <span className="text-neutral-600 dark:text-neutral-300">
                          {rec.advice}
                        </span>
                      </div>
                      <span className="font-mono font-semibold text-emerald-600 dark:text-emerald-400 shrink-0 whitespace-nowrap">
                        {rec.estimatedPopularityBoost}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}
        </>
      )}

      {/* SUB-TAB 2: A/B Blurb Optimizer */}
      {activeSubTab === 'blurb-ab' && (
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <p className="text-xs text-neutral-500 dark:text-neutral-400">
              Generate 3 market-tested back-cover blurb angles (High-Tension Cliffhanger, Character Mystery, Tagline Punch).
            </p>
            <button
              onClick={handleGenerateBlurbs}
              disabled={isGeneratingBlurbs}
              className="px-3 py-1.5 text-xs font-semibold text-white bg-neutral-900 dark:bg-white dark:text-neutral-900 rounded-lg hover:bg-neutral-800 dark:hover:bg-neutral-100 transition-colors flex items-center gap-1.5 disabled:opacity-50"
            >
              {isGeneratingBlurbs ? (
                <>
                  <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                  <span>Synthesizing Blurbs...</span>
                </>
              ) : (
                <>
                  <Layers className="w-3.5 h-3.5" />
                  <span>Generate 3 A/B Angles</span>
                </>
              )}
            </button>
          </div>

          {blurbError && (
            <div className="p-3 bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-900/50 rounded-lg text-xs text-rose-800 dark:text-rose-200">
              {blurbError}
            </div>
          )}

          {blurbVariations.length === 0 && !isGeneratingBlurbs && (
            <div className="py-8 text-center border-2 border-dashed border-neutral-200 dark:border-neutral-800 rounded-xl p-4">
              <p className="text-xs text-neutral-500 dark:text-neutral-400 mb-2">
                Click "Generate 3 A/B Angles" to have Gemini create 3 commercial variations of your blurb with estimated hook scores.
              </p>
            </div>
          )}

          {blurbVariations.length > 0 && (
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {blurbVariations.map((item, idx) => (
                <div
                  key={idx}
                  className="p-4 bg-neutral-50 dark:bg-neutral-800/40 rounded-xl border border-neutral-200/60 dark:border-neutral-800 flex flex-col justify-between"
                >
                  <div>
                    <div className="flex items-center justify-between text-xs mb-1">
                      <span className="font-bold text-neutral-900 dark:text-neutral-100">
                        {item.angleName}
                      </span>
                      <span className="font-mono text-purple-600 dark:text-purple-400 font-semibold">
                        Hook: {item.projectedHookScore}/100
                      </span>
                    </div>

                    <div className="font-serif italic text-xs text-neutral-800 dark:text-neutral-200 my-2 font-medium">
                      "{item.tagline}"
                    </div>

                    <p className="text-xs text-neutral-600 dark:text-neutral-300 leading-relaxed mb-3">
                      {item.blurbText}
                    </p>

                    <div className="text-[11px] text-neutral-500 mb-3 border-t border-neutral-200/50 dark:border-neutral-700/50 pt-2">
                      <span className="font-semibold text-neutral-700 dark:text-neutral-300">
                        Trigger:
                      </span>{' '}
                      {item.targetReaderTrigger}
                    </div>
                  </div>

                  <button
                    onClick={() => handleApplyBlurb(item.blurbText, idx)}
                    className="w-full py-1.5 px-3 text-xs font-semibold rounded-lg border border-neutral-300 dark:border-neutral-700 hover:bg-neutral-100 dark:hover:bg-neutral-800 transition-colors flex items-center justify-center gap-1.5"
                  >
                    {appliedBlurbIndex === idx ? (
                      <>
                        <Check className="w-3.5 h-3.5 text-emerald-600" />
                        <span className="text-emerald-600">Applied to Manuscript!</span>
                      </>
                    ) : (
                      <>
                        <Copy className="w-3.5 h-3.5" />
                        <span>Apply to Synopsis</span>
                      </>
                    )}
                  </button>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
};
