import React, { useState } from 'react';
import { Book, Award } from 'lucide-react';
import { BookProject } from '../types/book';

interface BookCoverPreviewProps {
  book: BookProject;
  popularityScore: number;
  bestsellerTier: string;
}

export const BookCoverPreview: React.FC<BookCoverPreviewProps> = ({
  book,
  popularityScore,
  bestsellerTier,
}) => {
  const [imageError, setImageError] = useState(false);

  return (
    <div className="flex flex-col items-center">
      {/* 3D Realistic Book Cover Frame */}
      <div className="relative group perspective-1000">
        <div className="relative w-44 sm:w-52 aspect-[3/4] rounded-r-md rounded-l-xs overflow-hidden shadow-2xl transition-transform duration-300 group-hover:scale-102 group-hover:-rotate-1 border border-neutral-800/20 bg-neutral-900 flex flex-col justify-between">
          {/* Subtle Spine Highlight Line */}
          <div className="absolute left-0 top-0 bottom-0 w-3 bg-gradient-to-r from-black/40 via-white/10 to-transparent z-20 pointer-events-none" />
          <div className="absolute left-3 top-0 bottom-0 w-[1px] bg-black/20 z-20 pointer-events-none" />

          {/* Cover Artwork or Stylized Editorial Graphic */}
          {book.coverImage && !imageError ? (
            <img
              src={book.coverImage}
              alt={book.title}
              referrerPolicy="no-referrer"
              onError={() => setImageError(true)}
              className="absolute inset-0 w-full h-full object-cover z-0"
            />
          ) : (
            <div
              className={`absolute inset-0 bg-gradient-to-br ${
                book.coverGradient || 'from-indigo-950 via-slate-900 to-neutral-950'
              } p-4 flex flex-col justify-between text-white z-0`}
            >
              <div className="pt-2">
                <span className="text-[10px] uppercase tracking-widest text-neutral-300 font-medium">
                  {book.genre}
                </span>
                <h3 className="font-editorial text-xl font-bold leading-tight mt-1 line-clamp-3 text-neutral-100">
                  {book.title || 'Untitled Book'}
                </h3>
              </div>

              <div className="flex items-center justify-center my-auto opacity-20">
                <Book className="w-16 h-16 text-white stroke-1" />
              </div>

              <div className="pb-2">
                <p className="text-xs font-semibold text-neutral-200 tracking-wide uppercase">
                  {book.author || 'Author Name'}
                </p>
                <p className="text-[10px] text-neutral-400 mt-0.5">
                  {book.publisherType}
                </p>
              </div>
            </div>
          )}

          {/* High-Gloss Sheen Overlay */}
          <div className="absolute inset-0 bg-gradient-to-tr from-black/30 via-transparent to-white/10 pointer-events-none z-10" />

          {/* Status Badge Over Cover */}
          {popularityScore >= 75 && (
            <div className="absolute top-3 right-3 z-20 bg-amber-500/90 backdrop-blur-xs text-neutral-950 text-[10px] font-bold px-2 py-0.5 rounded shadow flex items-center gap-1">
              <Award className="w-3 h-3" />
              <span>Projected Hit</span>
            </div>
          )}
        </div>

        {/* 3D Drop Shadow Below Book */}
        <div className="w-40 sm:w-48 h-3 mx-auto mt-2 bg-neutral-900/20 dark:bg-black/40 rounded-full blur-md" />
      </div>

      {/* Book Metadata Line adhering to Zero-Pill rule */}
      <div className="mt-3 text-center">
        <h4 className="text-sm font-semibold text-neutral-900 dark:text-neutral-100 line-clamp-1">
          {book.title || 'Untitled Manuscript'}
        </h4>
        <div className="flex items-center justify-center gap-2 text-xs text-neutral-500 dark:text-neutral-400 mt-0.5">
          <span>{book.author || 'Anonymous'}</span>
          <span aria-hidden="true">·</span>
          <span>{book.pageCount} pages</span>
          <span aria-hidden="true">·</span>
          <span>${book.price.toFixed(2)}</span>
        </div>
      </div>
    </div>
  );
};
