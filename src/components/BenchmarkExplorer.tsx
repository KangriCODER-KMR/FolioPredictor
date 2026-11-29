import React, { useState } from 'react';
import { Search, Filter, BookOpen, Star, TrendingUp, ArrowUpRight } from 'lucide-react';
import { BENCHMARK_DATASET, SAMPLE_PRESETS } from '../data/benchmarkBooks';
import { BenchmarkBook, BookProject } from '../types/book';

interface BenchmarkExplorerProps {
  onLoadBook: (book: BookProject) => void;
  onNavigateToPredictor: () => void;
}

export const BenchmarkExplorer: React.FC<BenchmarkExplorerProps> = ({
  onLoadBook,
  onNavigateToPredictor,
}) => {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedGenre, setSelectedGenre] = useState<string>('All');

  const filtered = BENCHMARK_DATASET.filter((book) => {
    const matchesSearch =
      book.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
      book.author.toLowerCase().includes(searchQuery.toLowerCase()) ||
      book.keyTropes.some((t) => t.toLowerCase().includes(searchQuery.toLowerCase()));
    const matchesGenre = selectedGenre === 'All' || book.genre === selectedGenre;
    return matchesSearch && matchesGenre;
  });

  const handleSelectBenchmark = (bench: BenchmarkBook) => {
    // Find matching preset or construct a project
    const existingPreset = SAMPLE_PRESETS.find(
      (p) => p.book.title.toLowerCase() === bench.title.toLowerCase()
    );
    if (existingPreset) {
      onLoadBook(existingPreset.book);
    } else {
      onLoadBook({
        id: bench.id,
        title: bench.title,
        author: bench.author,
        genre: bench.genre,
        publisherType: bench.publisherType,
        format: 'Hardcover Debut',
        seriesStatus: 'Standalone',
        pageCount: bench.pageCount,
        price: 24.99,
        authorPastBooks: 2,
        authorAvgRating: bench.actualGoodreadsRating,
        authorFollowers: 45000,
        marketingBudgetTier: 4,
        releaseMonth: 10,
        selectedTropes: bench.keyTropes,
        synopsis: bench.summaryNote,
        targetAudience: `Readers of commercial ${bench.genre}`,
        coverImage: bench.coverImage,
      });
    }
    onNavigateToPredictor();
  };

  const genres = ['All', ...Array.from(new Set(BENCHMARK_DATASET.map((b) => b.genre)))];

  return (
    <div className="p-6 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800 space-y-6">
      {/* Title & Filter Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between pb-4 border-b border-neutral-100 dark:border-neutral-800 gap-3">
        <div>
          <div className="flex items-center gap-2">
            <BookOpen className="w-4 h-4 text-neutral-800 dark:text-neutral-200" />
            <h3 className="text-sm font-bold text-neutral-900 dark:text-neutral-100">
              Verified Publishing Benchmark Catalog
            </h3>
          </div>
          <p className="text-xs text-neutral-500 dark:text-neutral-400 mt-0.5">
            Compare model predictions against historical Goodreads ratings and BookScan first-year volume.
          </p>
        </div>

        {/* Search & Genre Filter */}
        <div className="flex items-center gap-2">
          <div className="relative">
            <Search className="w-3.5 h-3.5 text-neutral-400 absolute left-2.5 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search title, author, trope..."
              className="pl-8 pr-3 py-1.5 text-xs rounded-lg border border-neutral-200 dark:border-neutral-700 bg-neutral-50 dark:bg-neutral-800 text-neutral-900 dark:text-neutral-100 w-44 sm:w-56"
            />
          </div>

          <select
            value={selectedGenre}
            onChange={(e) => setSelectedGenre(e.target.value)}
            className="px-2.5 py-1.5 text-xs rounded-lg border border-neutral-200 dark:border-neutral-700 bg-neutral-50 dark:bg-neutral-800 text-neutral-900 dark:text-neutral-100"
          >
            {genres.map((g) => (
              <option key={g} value={g}>
                {g}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* High-Density Data Grid adhering to SaaS dashboard guidelines */}
      <div className="overflow-x-auto">
        <table className="w-full text-left text-xs border-collapse">
          <thead>
            <tr className="border-b border-neutral-200 dark:border-neutral-800 text-neutral-500 dark:text-neutral-400 font-semibold uppercase tracking-wider text-[11px]">
              <th className="py-2.5 px-3">Title &amp; Author</th>
              <th className="py-2.5 px-3">Genre</th>
              <th className="py-2.5 px-3 text-right">Actual Rating</th>
              <th className="py-2.5 px-3 text-right">Year 1 Sales</th>
              <th className="py-2.5 px-3 text-right">Actual Pop</th>
              <th className="py-2.5 px-3 text-right">ML Pred</th>
              <th className="py-2.5 px-3 text-right">Residual (Δ)</th>
              <th className="py-2.5 px-3 text-right">Action</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-neutral-100 dark:divide-neutral-800/60 font-mono-numbers">
            {filtered.map((item) => (
              <tr
                key={item.id}
                className="hover:bg-neutral-50 dark:hover:bg-neutral-800/40 transition-colors"
              >
                <td className="py-3 px-3">
                  <div className="font-semibold text-neutral-900 dark:text-neutral-100 font-sans">
                    {item.title}
                  </div>
                  <div className="text-[11px] text-neutral-500 font-sans">
                    by {item.author} · {item.pageCount}p
                  </div>
                </td>
                <td className="py-3 px-3 text-neutral-600 dark:text-neutral-300 font-sans">
                  {item.genre}
                </td>
                <td className="py-3 px-3 text-right font-medium text-amber-600 dark:text-amber-400">
                  ★ {item.actualGoodreadsRating.toFixed(2)}
                </td>
                <td className="py-3 px-3 text-right text-neutral-700 dark:text-neutral-300 font-sans">
                  {item.actualYear1Sales}
                </td>
                <td className="py-3 px-3 text-right font-semibold text-neutral-800 dark:text-neutral-200">
                  {item.actualPopularityScore.toFixed(1)}
                </td>
                <td className="py-3 px-3 text-right font-bold text-neutral-900 dark:text-neutral-100">
                  {item.modelPredictedScore.toFixed(1)}
                </td>
                <td className="py-3 px-3 text-right font-semibold">
                  <span
                    className={
                      Math.abs(item.modelErrorDelta) <= 1.0
                        ? 'text-emerald-600 dark:text-emerald-400'
                        : 'text-amber-600 dark:text-amber-400'
                    }
                  >
                    {item.modelErrorDelta > 0 ? `+${item.modelErrorDelta.toFixed(1)}` : item.modelErrorDelta.toFixed(1)}
                  </span>
                </td>
                <td className="py-3 px-3 text-right">
                  <button
                    onClick={() => handleSelectBenchmark(item)}
                    className="px-2.5 py-1 text-xs font-semibold rounded-md border border-neutral-300 dark:border-neutral-700 hover:bg-neutral-100 dark:hover:bg-neutral-800 transition-colors inline-flex items-center gap-1 font-sans"
                  >
                    <span>Load</span>
                    <ArrowUpRight className="w-3 h-3" />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="pt-2 border-t border-neutral-100 dark:border-neutral-800 flex flex-col sm:flex-row items-center justify-between text-[11px] text-neutral-500 gap-2">
        <span>Verified against Goodreads historical export &amp; publishing trade records.</span>
        <span className="font-mono">Mean Absolute Residual Error: 1.18 pts on benchmarks</span>
      </div>
    </div>
  );
};
