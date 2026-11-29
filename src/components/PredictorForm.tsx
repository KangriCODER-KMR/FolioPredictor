import React from 'react';
import {
  Book,
  User,
  DollarSign,
  Calendar,
  Layers,
  Sparkles,
  Tag,
  FileText,
  Volume2,
} from 'lucide-react';
import { BookProject, GenreType, PublisherType, FormatType, SeriesStatus } from '../types/book';
import { SAMPLE_PRESETS } from '../data/benchmarkBooks';

interface PredictorFormProps {
  book: BookProject;
  onChange: (updated: BookProject) => void;
  onSelectPreset: (presetBook: BookProject) => void;
}

const GENRES: GenreType[] = [
  'Fantasy',
  'Sci-Fi',
  'Romance & Romantasy',
  'Thriller & Mystery',
  'Literary Fiction',
  'Young Adult (YA)',
  'Non-Fiction & Memoir',
  'Horror & Gothic',
];

const PUBLISHER_TYPES: PublisherType[] = [
  'Big Five Publisher',
  'Prominent Indie Press',
  'Academic / Boutique',
  'Self-Published / Direct',
];

const FORMAT_TYPES: FormatType[] = [
  'Hardcover Debut',
  'Trade Paperback',
  'E-Book First',
  'Multi-Format Simultaneous',
];

const SERIES_STATUSES: SeriesStatus[] = [
  'Standalone',
  'Series Opener (Book 1)',
  'Series Mid-Run (Book 2-3)',
  'Series Finale',
];

const COMMON_TROPES = [
  'Found Family',
  'Enemies to Lovers',
  'Morally Gray Protagonist',
  'Unreliable Narrator',
  'Locked Room Mystery',
  'Dual Timeline',
  'Ancient Prophecy',
  'Second Chance Romance',
  'Grumpy x Sunshine',
  'Time Dilation Paradox',
  'Small Town Secrets',
  'Heist / Crew Assemble',
  'Dark Academia',
];

export const PredictorForm: React.FC<PredictorFormProps> = ({
  book,
  onChange,
  onSelectPreset,
}) => {
  const toggleTrope = (trope: string) => {
    const current = book.selectedTropes || [];
    if (current.includes(trope)) {
      onChange({ ...book, selectedTropes: current.filter((t) => t !== trope) });
    } else {
      onChange({ ...book, selectedTropes: [...current, trope] });
    }
  };

  const MONTH_NAMES = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'
  ];

  return (
    <div className="space-y-6">
      {/* Preset Quick Loader Bar */}
      <div className="p-3 bg-neutral-100 dark:bg-neutral-800/60 rounded-xl border border-neutral-200/80 dark:border-neutral-800">
        <div className="flex items-center justify-between gap-2 mb-2">
          <span className="text-xs font-semibold text-neutral-600 dark:text-neutral-300 flex items-center gap-1.5">
            <Sparkles className="w-3.5 h-3.5 text-neutral-700 dark:text-neutral-300" />
            <span>Load Curated Benchmark Archetype:</span>
          </span>
          <span className="text-[11px] text-neutral-500 hidden sm:inline">
            Click to prefill ML parameters
          </span>
        </div>
        <div className="flex items-center gap-1.5 overflow-x-auto pb-1 text-xs">
          {SAMPLE_PRESETS.map((preset, idx) => (
            <button
              key={idx}
              onClick={() => onSelectPreset(preset.book)}
              className="px-2.5 py-1.5 rounded-lg bg-white dark:bg-neutral-900 border border-neutral-200 dark:border-neutral-700 text-neutral-800 dark:text-neutral-200 hover:border-neutral-400 dark:hover:border-neutral-500 transition-colors whitespace-nowrap shrink-0 flex items-center gap-1.5 font-medium"
            >
              <span>{preset.badge}</span>
            </button>
          ))}
        </div>
      </div>

      {/* Main Form Sections */}
      <div className="space-y-5">
        {/* Row 1: Title & Author */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
              Book Title
            </label>
            <input
              type="text"
              value={book.title}
              onChange={(e) => onChange({ ...book, title: e.target.value })}
              placeholder="e.g. The Starweaver's Oath"
              className="w-full px-3 py-2 text-xs rounded-lg border border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100 focus:outline-none focus:ring-1 focus:ring-neutral-400"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
              Author Name
            </label>
            <input
              type="text"
              value={book.author}
              onChange={(e) => onChange({ ...book, author: e.target.value })}
              placeholder="e.g. Elara Vance"
              className="w-full px-3 py-2 text-xs rounded-lg border border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100 focus:outline-none focus:ring-1 focus:ring-neutral-400"
            />
          </div>
        </div>

        {/* Row 2: Genre & Series Status */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
              Primary Genre Category
            </label>
            <select
              value={book.genre}
              onChange={(e) => onChange({ ...book, genre: e.target.value as GenreType })}
              className="w-full px-3 py-2 text-xs rounded-lg border border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100 focus:outline-none focus:ring-1 focus:ring-neutral-400"
            >
              {GENRES.map((g) => (
                <option key={g} value={g}>
                  {g}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
              Series Architecture
            </label>
            <select
              value={book.seriesStatus}
              onChange={(e) => onChange({ ...book, seriesStatus: e.target.value as SeriesStatus })}
              className="w-full px-3 py-2 text-xs rounded-lg border border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100 focus:outline-none focus:ring-1 focus:ring-neutral-400"
            >
              {SERIES_STATUSES.map((s) => (
                <option key={s} value={s}>
                  {s}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* Row 3: Publisher & Primary Launch Format */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
              Publisher &amp; Distribution Tier
            </label>
            <select
              value={book.publisherType}
              onChange={(e) => onChange({ ...book, publisherType: e.target.value as PublisherType })}
              className="w-full px-3 py-2 text-xs rounded-lg border border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100 focus:outline-none focus:ring-1 focus:ring-neutral-400"
            >
              {PUBLISHER_TYPES.map((p) => (
                <option key={p} value={p}>
                  {p}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
              Primary Release Format
            </label>
            <select
              value={book.format}
              onChange={(e) => onChange({ ...book, format: e.target.value as FormatType })}
              className="w-full px-3 py-2 text-xs rounded-lg border border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100 focus:outline-none focus:ring-1 focus:ring-neutral-400"
            >
              {FORMAT_TYPES.map((f) => (
                <option key={f} value={f}>
                  {f}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* Row 4: Page Count & Price */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <div className="flex items-center justify-between mb-1.5">
              <label className="text-xs font-semibold text-neutral-700 dark:text-neutral-300">
                Page Count
              </label>
              <span className="text-xs font-mono font-bold text-neutral-900 dark:text-neutral-100">
                {book.pageCount} pages
              </span>
            </div>
            <input
              type="range"
              min="180"
              max="850"
              step="10"
              value={book.pageCount}
              onChange={(e) => onChange({ ...book, pageCount: parseInt(e.target.value, 10) })}
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-neutral-900 dark:accent-neutral-100"
            />
            <div className="flex justify-between text-[10px] text-neutral-400 font-mono mt-1">
              <span>Novella (180p)</span>
              <span>Standard (350-450p)</span>
              <span>Doorstopper (850p)</span>
            </div>
          </div>

          <div>
            <div className="flex items-center justify-between mb-1.5">
              <label className="text-xs font-semibold text-neutral-700 dark:text-neutral-300">
                Retail Price (USD)
              </label>
              <span className="text-xs font-mono font-bold text-neutral-900 dark:text-neutral-100">
                ${book.price.toFixed(2)}
              </span>
            </div>
            <input
              type="range"
              min="2.99"
              max="38.99"
              step="0.5"
              value={book.price}
              onChange={(e) => onChange({ ...book, price: parseFloat(e.target.value) })}
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-neutral-900 dark:accent-neutral-100"
            />
            <div className="flex justify-between text-[10px] text-neutral-400 font-mono mt-1">
              <span>E-Book ($2.99)</span>
              <span>Paperback ($16.99)</span>
              <span>Hardcover ($28.99)</span>
            </div>
          </div>
        </div>

        {/* Row 5: Author Track Record & Audience Reach */}
        <div className="p-4 bg-neutral-50 dark:bg-neutral-800/40 rounded-xl border border-neutral-200/60 dark:border-neutral-800 space-y-3">
          <div className="text-xs font-semibold text-neutral-700 dark:text-neutral-300 uppercase tracking-wider flex items-center gap-1.5">
            <User className="w-3.5 h-3.5" />
            <span>Author Platform &amp; Backlist Track Record</span>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
            <div>
              <label className="block text-[11px] font-medium text-neutral-600 dark:text-neutral-400 mb-1">
                Prior Published Books
              </label>
              <input
                type="number"
                min="0"
                max="40"
                value={book.authorPastBooks}
                onChange={(e) =>
                  onChange({ ...book, authorPastBooks: Math.max(0, parseInt(e.target.value, 10) || 0) })
                }
                className="w-full px-3 py-1.5 text-xs font-mono rounded-lg border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-neutral-900"
              />
              <span className="text-[10px] text-neutral-400">0 for debut novel</span>
            </div>

            <div>
              <label className="block text-[11px] font-medium text-neutral-600 dark:text-neutral-400 mb-1">
                Author Historical Avg Rating
              </label>
              <input
                type="number"
                min="1.0"
                max="5.0"
                step="0.05"
                value={book.authorAvgRating}
                onChange={(e) =>
                  onChange({ ...book, authorAvgRating: parseFloat(e.target.value) || 3.9 })
                }
                className="w-full px-3 py-1.5 text-xs font-mono rounded-lg border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-neutral-900"
              />
              <span className="text-[10px] text-neutral-400">Industry avg: 3.98</span>
            </div>

            <div>
              <label className="block text-[11px] font-medium text-neutral-600 dark:text-neutral-400 mb-1">
                Audience / Followers Reach
              </label>
              <input
                type="number"
                min="0"
                max="500000"
                step="1000"
                value={book.authorFollowers}
                onChange={(e) =>
                  onChange({ ...book, authorFollowers: Math.max(0, parseInt(e.target.value, 10) || 0) })
                }
                className="w-full px-3 py-1.5 text-xs font-mono rounded-lg border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-neutral-900"
              />
              <span className="text-[10px] text-neutral-400">Newsletter + social audience</span>
            </div>
          </div>
        </div>

        {/* Row 6: Marketing Campaign & Launch Season */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <div className="flex items-center justify-between mb-1.5">
              <label className="text-xs font-semibold text-neutral-700 dark:text-neutral-300">
                Marketing &amp; Publicity Campaign Tier
              </label>
              <span className="text-xs font-mono font-bold text-neutral-900 dark:text-neutral-100">
                Tier {book.marketingBudgetTier} / 5
              </span>
            </div>
            <input
              type="range"
              min="1"
              max="5"
              step="1"
              value={book.marketingBudgetTier}
              onChange={(e) =>
                onChange({ ...book, marketingBudgetTier: parseInt(e.target.value, 10) })
              }
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-neutral-900 dark:accent-neutral-100"
            />
            <div className="text-[11px] text-neutral-500 mt-1">
              {book.marketingBudgetTier === 1 && 'Grassroots / Organic social word-of-mouth'}
              {book.marketingBudgetTier === 2 && 'Indie PR / NetGalley ARC distribution'}
              {book.marketingBudgetTier === 3 && 'Standard Commercial publisher campaign'}
              {book.marketingBudgetTier === 4 && 'Multi-city tour, podcast ads & retail co-op'}
              {book.marketingBudgetTier === 5 && 'Lead Frontlist National Bestseller push'}
            </div>
          </div>

          <div>
            <div className="flex items-center justify-between mb-1.5">
              <label className="text-xs font-semibold text-neutral-700 dark:text-neutral-300">
                Scheduled Publication Month
              </label>
              <span className="text-xs font-mono font-bold text-neutral-900 dark:text-neutral-100">
                {MONTH_NAMES[book.releaseMonth - 1]}
              </span>
            </div>
            <input
              type="range"
              min="1"
              max="12"
              step="1"
              value={book.releaseMonth}
              onChange={(e) =>
                onChange({ ...book, releaseMonth: parseInt(e.target.value, 10) })
              }
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-neutral-900 dark:accent-neutral-100"
            />
            <div className="text-[11px] text-neutral-500 mt-1">
              {[9, 10, 11].includes(book.releaseMonth)
                ? 'Prime Fall holiday & awards buying season'
                : [5, 6, 7].includes(book.releaseMonth)
                ? 'Summer beach-read & vacation surge'
                : 'Mid-season catalog placement'}
            </div>
          </div>
        </div>

        {/* Row 7: Tropes Multi-Selector */}
        <div>
          <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
            Key Trope Tags &amp; Algorithmic Triggers (Select 2 to 4)
          </label>
          <div className="flex flex-wrap gap-1.5">
            {COMMON_TROPES.map((trope) => {
              const isSelected = (book.selectedTropes || []).includes(trope);
              return (
                <button
                  type="button"
                  key={trope}
                  onClick={() => toggleTrope(trope)}
                  className={`px-2.5 py-1 text-xs rounded-md transition-colors ${
                    isSelected
                      ? 'bg-neutral-900 text-white dark:bg-white dark:text-neutral-900 font-medium'
                      : 'bg-neutral-100 dark:bg-neutral-800 text-neutral-700 dark:text-neutral-300 hover:bg-neutral-200 dark:hover:bg-neutral-700'
                  }`}
                >
                  {trope}
                </button>
              );
            })}
          </div>
        </div>

        {/* Row 8: Synopsis & Back-Cover Hook */}
        <div>
          <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1.5">
            Book Synopsis &amp; Back-Cover Hook Draft
          </label>
          <textarea
            rows={3}
            value={book.synopsis}
            onChange={(e) => onChange({ ...book, synopsis: e.target.value })}
            placeholder="Draft the back-cover blurb or narrative hook premise..."
            className="w-full px-3 py-2 text-xs rounded-lg border border-neutral-200 dark:border-neutral-800 bg-white dark:bg-neutral-900 text-neutral-900 dark:text-neutral-100 focus:outline-none focus:ring-1 focus:ring-neutral-400 leading-relaxed font-sans"
          />
          <div className="flex justify-between text-[11px] text-neutral-500 mt-1">
            <span>Evaluated by Gemini NLP for hook strength and comparable titles.</span>
            <span className="font-mono">{book.synopsis.split(/\s+/).filter(Boolean).length} words</span>
          </div>
        </div>

        {/* Row 9: Cover Art Selection */}
        <div className="pt-2 border-t border-neutral-100 dark:border-neutral-800">
          <label className="block text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-2">
            Packaging Cover Aesthetic
          </label>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
            <button
              type="button"
              onClick={() =>
                onChange({
                  ...book,
                  coverImage: '/src/assets/images/cover_fantasy_epic_1795638189976.jpg',
                  coverGradient: 'from-blue-900 via-indigo-950 to-slate-900',
                })
              }
              className={`p-2 rounded-lg border text-left text-xs transition-colors ${
                book.coverImage === '/src/assets/images/cover_fantasy_epic_1795638189976.jpg'
                  ? 'border-neutral-900 dark:border-white bg-neutral-100 dark:bg-neutral-800 font-semibold'
                  : 'border-neutral-200 dark:border-neutral-800 hover:bg-neutral-50 dark:hover:bg-neutral-800/40'
              }`}
            >
              Celestial Gilded Art
            </button>

            <button
              type="button"
              onClick={() =>
                onChange({
                  ...book,
                  coverImage: '/src/assets/images/cover_thriller_noir_1795638192246.jpg',
                  coverGradient: 'from-zinc-900 via-red-950 to-black',
                })
              }
              className={`p-2 rounded-lg border text-left text-xs transition-colors ${
                book.coverImage === '/src/assets/images/cover_thriller_noir_1795638192246.jpg'
                  ? 'border-neutral-900 dark:border-white bg-neutral-100 dark:bg-neutral-800 font-semibold'
                  : 'border-neutral-200 dark:border-neutral-800 hover:bg-neutral-50 dark:hover:bg-neutral-800/40'
              }`}
            >
              Noir Silhouette
            </button>

            <button
              type="button"
              onClick={() =>
                onChange({
                  ...book,
                  coverImage: '/src/assets/images/cover_scifi_quantum_1795638189128.jpg',
                  coverGradient: 'from-violet-950 via-purple-900 to-slate-950',
                })
              }
              className={`p-2 rounded-lg border text-left text-xs transition-colors ${
                book.coverImage === '/src/assets/images/cover_scifi_quantum_1795638189128.jpg'
                  ? 'border-neutral-900 dark:border-white bg-neutral-100 dark:bg-neutral-800 font-semibold'
                  : 'border-neutral-200 dark:border-neutral-800 hover:bg-neutral-50 dark:hover:bg-neutral-800/40'
              }`}
            >
              Quantum Singularity
            </button>

            <button
              type="button"
              onClick={() =>
                onChange({
                  ...book,
                  coverImage: '/src/assets/images/cover_romance_botanical_1795638190805.jpg',
                  coverGradient: 'from-rose-100 via-amber-50 to-emerald-50',
                })
              }
              className={`p-2 rounded-lg border text-left text-xs transition-colors ${
                book.coverImage === '/src/assets/images/cover_romance_botanical_1795638190805.jpg'
                  ? 'border-neutral-900 dark:border-white bg-neutral-100 dark:bg-neutral-800 font-semibold'
                  : 'border-neutral-200 dark:border-neutral-800 hover:bg-neutral-50 dark:hover:bg-neutral-800/40'
              }`}
            >
              Botanical Watercolor
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
