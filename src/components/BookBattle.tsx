import React, { useState } from 'react';
import { Swords, Trophy, ArrowRight, Star, TrendingUp, Flame } from 'lucide-react';
import { BookProject } from '../types/book';
import { SAMPLE_PRESETS } from '../data/benchmarkBooks';
import { predictBookPopularity } from '../ml/predictiveModel';
import { BookCoverPreview } from './BookCoverPreview';

export const BookBattle: React.FC = () => {
  const [bookA, setBookA] = useState<BookProject>(SAMPLE_PRESETS[0].book);
  const [bookB, setBookB] = useState<BookProject>(SAMPLE_PRESETS[1].book);

  const predA = predictBookPopularity(bookA);
  const predB = predictBookPopularity(bookB);

  const isAWinner = predA.popularityScore >= predB.popularityScore;
  const scoreDelta = Math.abs(predA.popularityScore - predB.popularityScore);

  return (
    <div className="p-6 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800 space-y-6">
      {/* Header */}
      <div className="pb-4 border-b border-neutral-100 dark:border-neutral-800">
        <div className="flex items-center gap-2">
          <Swords className="w-4 h-4 text-neutral-800 dark:text-neutral-200" />
          <h3 className="text-sm font-bold text-neutral-900 dark:text-neutral-100">
            Head-to-Head A/B Manuscript Battle
          </h3>
        </div>
        <p className="text-xs text-neutral-500 dark:text-neutral-400 mt-0.5">
          Benchmark two competing drafts, titles, or marketing packages to simulate which captures superior commercial traction.
        </p>
      </div>

      {/* Preset Pickers for Battle */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pb-2">
        <div className="p-3 bg-neutral-50 dark:bg-neutral-800/40 rounded-lg border border-neutral-200/60 dark:border-neutral-800">
          <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
            Select Contender A:
          </label>
          <select
            value={bookA.id}
            onChange={(e) => {
              const found = SAMPLE_PRESETS.find((p) => p.book.id === e.target.value);
              if (found) setBookA(found.book);
            }}
            className="w-full px-3 py-1.5 text-xs rounded-lg border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100"
          >
            {SAMPLE_PRESETS.map((p) => (
              <option key={p.book.id} value={p.book.id}>
                {p.book.title} ({p.book.genre})
              </option>
            ))}
          </select>
        </div>

        <div className="p-3 bg-neutral-50 dark:bg-neutral-800/40 rounded-lg border border-neutral-200/60 dark:border-neutral-800">
          <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
            Select Contender B:
          </label>
          <select
            value={bookB.id}
            onChange={(e) => {
              const found = SAMPLE_PRESETS.find((p) => p.book.id === e.target.value);
              if (found) setBookB(found.book);
            }}
            className="w-full px-3 py-1.5 text-xs rounded-lg border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100"
          >
            {SAMPLE_PRESETS.map((p) => (
              <option key={p.book.id} value={p.book.id}>
                {p.book.title} ({p.book.genre})
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Winner Banner */}
      <div className="p-4 bg-neutral-900 text-white dark:bg-neutral-100 dark:text-neutral-900 rounded-xl flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-amber-500/20 text-amber-400 dark:text-amber-600 flex items-center justify-center">
            <Trophy className="w-5 h-5 text-amber-400" />
          </div>
          <div>
            <div className="text-xs uppercase tracking-wider font-semibold opacity-70">
              Machine Learning Projected Winner
            </div>
            <div className="text-sm font-bold">
              {isAWinner ? bookA.title : bookB.title} (+{scoreDelta.toFixed(1)} Popularity Advantage)
            </div>
          </div>
        </div>
        <div className="text-right font-mono text-xs hidden sm:block opacity-80">
          Confidence Spread: {scoreDelta > 10 ? 'High Separation' : 'Tightly Contested'}
        </div>
      </div>

      {/* Side-by-Side Comparison Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 items-start">
        {/* Book A Card */}
        <div
          className={`p-5 rounded-xl border transition-all ${
            isAWinner
              ? 'border-emerald-500/60 bg-emerald-50/20 dark:bg-emerald-950/20'
              : 'border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900'
          }`}
        >
          <div className="flex items-center justify-between mb-4">
            <span className="text-xs font-bold uppercase tracking-wider text-neutral-500">
              Contender A
            </span>
            {isAWinner && (
              <span className="text-xs font-semibold text-emerald-600 dark:text-emerald-400 flex items-center gap-1 font-mono">
                <Trophy className="w-3.5 h-3.5" /> WINNER (+{scoreDelta.toFixed(1)})
              </span>
            )}
          </div>

          <div className="flex flex-col items-center mb-4">
            <BookCoverPreview
              book={bookA}
              popularityScore={predA.popularityScore}
              bestsellerTier={predA.bestsellerTier}
            />
          </div>

          <div className="space-y-3 pt-3 border-t border-neutral-200/60 dark:border-neutral-800 text-xs">
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">Popularity Score:</span>
              <span className="font-mono font-bold text-sm text-neutral-900 dark:text-neutral-100">
                {predA.popularityScore.toFixed(1)} / 100
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">Bestseller Tier:</span>
              <span className="font-semibold text-neutral-800 dark:text-neutral-200">
                {predA.bestsellerTier}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">Estimated Rating:</span>
              <span className="font-mono font-bold text-amber-600">
                ★ {predA.predictedRating.toFixed(2)}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">Year 1 Sales:</span>
              <span className="font-mono font-semibold text-neutral-800 dark:text-neutral-200">
                {predA.estimatedSalesUnits.formatted}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">BookTok / Virality:</span>
              <span className="font-mono font-semibold text-orange-600">
                {predA.viralBookTokIndex} / 100
              </span>
            </div>
          </div>
        </div>

        {/* Book B Card */}
        <div
          className={`p-5 rounded-xl border transition-all ${
            !isAWinner
              ? 'border-emerald-500/60 bg-emerald-50/20 dark:bg-emerald-950/20'
              : 'border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900'
          }`}
        >
          <div className="flex items-center justify-between mb-4">
            <span className="text-xs font-bold uppercase tracking-wider text-neutral-500">
              Contender B
            </span>
            {!isAWinner && (
              <span className="text-xs font-semibold text-emerald-600 dark:text-emerald-400 flex items-center gap-1 font-mono">
                <Trophy className="w-3.5 h-3.5" /> WINNER (+{scoreDelta.toFixed(1)})
              </span>
            )}
          </div>

          <div className="flex flex-col items-center mb-4">
            <BookCoverPreview
              book={bookB}
              popularityScore={predB.popularityScore}
              bestsellerTier={predB.bestsellerTier}
            />
          </div>

          <div className="space-y-3 pt-3 border-t border-neutral-200/60 dark:border-neutral-800 text-xs">
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">Popularity Score:</span>
              <span className="font-mono font-bold text-sm text-neutral-900 dark:text-neutral-100">
                {predB.popularityScore.toFixed(1)} / 100
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">Bestseller Tier:</span>
              <span className="font-semibold text-neutral-800 dark:text-neutral-200">
                {predB.bestsellerTier}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">Estimated Rating:</span>
              <span className="font-mono font-bold text-amber-600">
                ★ {predB.predictedRating.toFixed(2)}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">Year 1 Sales:</span>
              <span className="font-mono font-semibold text-neutral-800 dark:text-neutral-200">
                {predB.estimatedSalesUnits.formatted}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-500">BookTok / Virality:</span>
              <span className="font-mono font-semibold text-orange-600">
                {predB.viralBookTokIndex} / 100
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
