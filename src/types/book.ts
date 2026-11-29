export type GenreType =
  | 'Fantasy'
  | 'Sci-Fi'
  | 'Romance & Romantasy'
  | 'Thriller & Mystery'
  | 'Literary Fiction'
  | 'Young Adult (YA)'
  | 'Non-Fiction & Memoir'
  | 'Horror & Gothic';

export type PublisherType =
  | 'Big Five Publisher'
  | 'Prominent Indie Press'
  | 'Academic / Boutique'
  | 'Self-Published / Direct';

export type FormatType =
  | 'Hardcover Debut'
  | 'Trade Paperback'
  | 'E-Book First'
  | 'Multi-Format Simultaneous';

export type SeriesStatus =
  | 'Standalone'
  | 'Series Opener (Book 1)'
  | 'Series Mid-Run (Book 2-3)'
  | 'Series Finale';

export interface BookProject {
  id: string;
  title: string;
  author: string;
  genre: GenreType;
  publisherType: PublisherType;
  format: FormatType;
  seriesStatus: SeriesStatus;
  pageCount: number;
  price: number;
  authorPastBooks: number;
  authorAvgRating: number;
  authorFollowers: number;
  marketingBudgetTier: number; // 1 to 5
  releaseMonth: number; // 1 to 12
  selectedTropes: string[];
  synopsis: string;
  targetAudience: string;
  coverImage?: string;
  coverGradient?: string;
}

export interface ShapContribution {
  featureKey: string;
  displayName: string;
  category: 'Core Metadata' | 'Author Reach' | 'Market & Timing' | 'Format & Pricing';
  impact: number; // positive or negative points relative to base
  rawDisplayValue: string;
  explanation: string;
}

export interface BestsellerTiers {
  blockbuster: number; // probability %
  commercialHit: number;
  midlist: number;
  longTail: number;
}

export interface PredictionResult {
  popularityScore: number; // 0 to 100
  predictedRating: number; // e.g. 4.18
  ratingConfidenceInterval: [number, number]; // [min, max]
  bestsellerTier:
    | 'National Blockbuster (Top 2%)'
    | 'Commercial Hit (Top 15%)'
    | 'Solid Midlist (Top 45%)'
    | 'Emergent Long-Tail';
  tierProbabilities: BestsellerTiers;
  estimatedYear1Reviews: {
    min: number;
    max: number;
    median: number;
  };
  estimatedSalesUnits: {
    min: number;
    max: number;
    formatted: string;
  };
  viralBookTokIndex: number; // 0 to 100
  readerRetentionIndex: number; // 0 to 100
  baseScore: number; // baseline prior
  shapWaterfall: ShapContribution[];
  dimensionScores: {
    genreMomentum: number;
    authorTraction: number;
    pricingEfficiency: number;
    hookPotential: number;
    seasonalityAlignment: number;
  };
}

export interface ComparableTitle {
  title: string;
  author: string;
  similarityReason: string;
}

export interface EditorialRecommendation {
  category: string;
  advice: string;
  estimatedPopularityBoost: string;
}

export interface GeminiEvaluation {
  hookStrengthScore: number;
  hookAnalysis: string;
  marketAlignmentScore: number;
  sentimentTone: string;
  comparableTitles: ComparableTitle[];
  demographicBreakdown: {
    bookTokGenZ: number;
    bookClubMillennials: number;
    genrePurists: number;
    casualMainstream: number;
  };
  actionableRecommendations: EditorialRecommendation[];
  viralPotentialAssessment: string;
}

export interface BlurbVariation {
  angleName: string;
  tagline: string;
  blurbText: string;
  projectedHookScore: number;
  targetReaderTrigger: string;
}

export interface BenchmarkBook {
  id: string;
  title: string;
  author: string;
  genre: GenreType;
  actualGoodreadsRating: number;
  actualReviewCount: number;
  actualYear1Sales: string;
  actualPopularityScore: number;
  modelPredictedScore: number;
  modelErrorDelta: number;
  coverImage: string;
  pageCount: number;
  publisherType: PublisherType;
  keyTropes: string[];
  summaryNote: string;
}
