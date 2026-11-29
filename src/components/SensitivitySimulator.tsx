import React, { useState } from 'react';
import { Sliders, Zap, CheckCircle2, AlertCircle } from 'lucide-react';
import { BookProject } from '../types/book';
import { computeSensitivityCurve, predictBookPopularity } from '../ml/predictiveModel';

interface SensitivitySimulatorProps {
  currentBook: BookProject;
  onUpdateBook: (updated: BookProject) => void;
}

export const SensitivitySimulator: React.FC<SensitivitySimulatorProps> = ({
  currentBook,
  onUpdateBook,
}) => {
  const [activeParam, setActiveParam] = useState<
    'price' | 'pageCount' | 'releaseMonth' | 'marketingBudgetTier' | 'authorFollowers'
  >('pageCount');

  // Compute curve data
  const curvePoints = computeSensitivityCurve(currentBook, activeParam);

  // Find max point on curve for optimal recommendation
  const optimalPoint = [...curvePoints].sort((a, b) => b.popularity - a.popularity)[0];
  const currentPoint = curvePoints.find((p) => p.isCurrent) || curvePoints[0];

  // SVG Chart Dimensions
  const chartWidth = 560;
  const chartHeight = 200;
  const padding = { top: 20, right: 30, bottom: 35, left: 45 };

  const minPop = Math.min(...curvePoints.map((p) => p.popularity), 30);
  const maxPop = Math.max(...curvePoints.map((p) => p.popularity), 95);

  const getSvgX = (index: number) => {
    return (
      padding.left +
      (index / (curvePoints.length - 1)) * (chartWidth - padding.left - padding.right)
    );
  };

  const getSvgY = (popularity: number) => {
    const range = maxPop - minPop || 1;
    const normalized = (popularity - minPop) / range;
    return chartHeight - padding.bottom - normalized * (chartHeight - padding.top - padding.bottom);
  };

  // Build SVG Path
  const svgPathD = curvePoints.reduce((acc, point, idx) => {
    const x = getSvgX(idx);
    const y = getSvgY(point.popularity);
    return idx === 0 ? `M ${x} ${y}` : `${acc} L ${x} ${y}`;
  }, '');

  // Parameter slider handlers
  const handlePriceChange = (val: number) => {
    onUpdateBook({ ...currentBook, price: val });
  };

  const handlePageChange = (val: number) => {
    onUpdateBook({ ...currentBook, pageCount: val });
  };

  const handleMonthChange = (val: number) => {
    onUpdateBook({ ...currentBook, releaseMonth: val });
  };

  const handleMarketingChange = (val: number) => {
    onUpdateBook({ ...currentBook, marketingBudgetTier: val });
  };

  const handleFollowersChange = (val: number) => {
    onUpdateBook({ ...currentBook, authorFollowers: val });
  };

  const MONTH_NAMES = [
    'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
  ];

  const deltaFromOptimal = optimalPoint.popularity - currentPoint.popularity;

  return (
    <div className="p-6 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800 space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 border-b border-neutral-100 dark:border-neutral-800">
        <div>
          <div className="flex items-center gap-2">
            <Sliders className="w-4 h-4 text-neutral-700 dark:text-neutral-300" />
            <h3 className="text-sm font-bold text-neutral-900 dark:text-neutral-100">
              What-If Sensitivity Simulator
            </h3>
          </div>
          <p className="text-xs text-neutral-500 dark:text-neutral-400 mt-0.5">
            Evaluate how shifting key variables affects the machine learning popularity response curve.
          </p>
        </div>

        {/* Tab switcher for parameters */}
        <div className="flex items-center gap-1 p-1 bg-neutral-100 dark:bg-neutral-800 rounded-lg text-xs font-medium">
          <button
            onClick={() => setActiveParam('pageCount')}
            className={`px-3 py-1.5 rounded-md transition-colors whitespace-nowrap ${
              activeParam === 'pageCount'
                ? 'bg-white dark:bg-neutral-700 text-neutral-900 dark:text-white shadow-xs'
                : 'text-neutral-600 dark:text-neutral-400 hover:text-neutral-900'
            }`}
          >
            Page Count
          </button>
          <button
            onClick={() => setActiveParam('price')}
            className={`px-3 py-1.5 rounded-md transition-colors whitespace-nowrap ${
              activeParam === 'price'
                ? 'bg-white dark:bg-neutral-700 text-neutral-900 dark:text-white shadow-xs'
                : 'text-neutral-600 dark:text-neutral-400 hover:text-neutral-900'
            }`}
          >
            Retail Price
          </button>
          <button
            onClick={() => setActiveParam('releaseMonth')}
            className={`px-3 py-1.5 rounded-md transition-colors whitespace-nowrap ${
              activeParam === 'releaseMonth'
                ? 'bg-white dark:bg-neutral-700 text-neutral-900 dark:text-white shadow-xs'
                : 'text-neutral-600 dark:text-neutral-400 hover:text-neutral-900'
            }`}
          >
            Launch Month
          </button>
          <button
            onClick={() => setActiveParam('marketingBudgetTier')}
            className={`px-3 py-1.5 rounded-md transition-colors whitespace-nowrap ${
              activeParam === 'marketingBudgetTier'
                ? 'bg-white dark:bg-neutral-700 text-neutral-900 dark:text-white shadow-xs'
                : 'text-neutral-600 dark:text-neutral-400 hover:text-neutral-900'
            }`}
          >
            Marketing Tier
          </button>
          <button
            onClick={() => setActiveParam('authorFollowers')}
            className={`px-3 py-1.5 rounded-md transition-colors whitespace-nowrap ${
              activeParam === 'authorFollowers'
                ? 'bg-white dark:bg-neutral-700 text-neutral-900 dark:text-white shadow-xs'
                : 'text-neutral-600 dark:text-neutral-400 hover:text-neutral-900'
            }`}
          >
            Author Reach
          </button>
        </div>
      </div>

      {/* Sensitivity Curve Chart */}
      <div className="bg-neutral-50 dark:bg-neutral-800/40 p-4 rounded-xl border border-neutral-200/60 dark:border-neutral-800">
        <div className="flex items-center justify-between text-xs mb-2">
          <span className="font-semibold text-neutral-700 dark:text-neutral-300">
            Simulated Popularity Elasticity Curve ({activeParam})
          </span>
          <div className="flex items-center gap-3 text-[11px] font-mono">
            <span className="flex items-center gap-1 text-emerald-600 dark:text-emerald-400">
              <span className="w-2 h-2 rounded-full bg-emerald-500" />
              Sweet Spot: {optimalPoint.label} ({optimalPoint.popularity.toFixed(1)} pts)
            </span>
            <span className="flex items-center gap-1 text-blue-600 dark:text-blue-400">
              <span className="w-2 h-2 rounded-full bg-blue-500" />
              Current Value: {currentPoint.label}
            </span>
          </div>
        </div>

        <div className="w-full overflow-x-auto">
          <svg
            className="w-full min-w-[500px] h-52 overflow-visible"
            viewBox={`0 0 ${chartWidth} ${chartHeight}`}
          >
            {/* Horizontal Grid lines */}
            {[0, 0.25, 0.5, 0.75, 1].map((pct, i) => {
              const y = chartHeight - padding.bottom - pct * (chartHeight - padding.top - padding.bottom);
              const labelScore = (minPop + pct * (maxPop - minPop)).toFixed(0);
              return (
                <g key={i}>
                  <line
                    x1={padding.left}
                    y1={y}
                    x2={chartWidth - padding.right}
                    y2={y}
                    stroke="currentColor"
                    className="text-neutral-200 dark:text-neutral-700/60"
                    strokeDasharray="3 3"
                  />
                  <text
                    x={padding.left - 8}
                    y={y + 4}
                    textAnchor="end"
                    className="text-[10px] font-mono fill-neutral-400"
                  >
                    {labelScore}
                  </text>
                </g>
              );
            })}

            {/* Gradient Fill under Curve */}
            <defs>
              <linearGradient id="curveGradient" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stopColor="#0284C7" stopOpacity="0.25" />
                <stop offset="100%" stopColor="#0284C7" stopOpacity="0.0" />
              </linearGradient>
            </defs>
            <path
              d={`${svgPathD} L ${getSvgX(curvePoints.length - 1)} ${chartHeight - padding.bottom} L ${getSvgX(0)} ${chartHeight - padding.bottom} Z`}
              fill="url(#curveGradient)"
            />

            {/* Main Spline Curve */}
            <path
              d={svgPathD}
              fill="none"
              stroke="#0284C7"
              strokeWidth="2.5"
              strokeLinecap="round"
              strokeLinejoin="round"
            />

            {/* Data points */}
            {curvePoints.map((pt, idx) => {
              const x = getSvgX(idx);
              const y = getSvgY(pt.popularity);
              const isBest = pt.label === optimalPoint.label;
              const isCurr = pt.isCurrent;

              return (
                <g key={idx}>
                  <circle
                    cx={x}
                    cy={y}
                    r={isCurr ? 6 : isBest ? 5 : 3.5}
                    className={`${
                      isCurr
                        ? 'fill-blue-600 stroke-white stroke-2'
                        : isBest
                        ? 'fill-emerald-600 stroke-white stroke-2'
                        : 'fill-neutral-400 dark:fill-neutral-600'
                    }`}
                  />
                  {/* X Axis Label */}
                  <text
                    x={x}
                    y={chartHeight - 12}
                    textAnchor="middle"
                    className="text-[10px] font-mono fill-neutral-500"
                  >
                    {pt.label}
                  </text>
                </g>
              );
            })}
          </svg>
        </div>
      </div>

      {/* Live Parameter Adjustment Controls */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Dynamic Slider Control based on active parameter */}
        <div className="p-4 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800">
          <div className="flex items-center justify-between mb-2">
            <span className="text-xs font-semibold text-neutral-700 dark:text-neutral-300 uppercase tracking-wider">
              Adjust {activeParam} In Real Time
            </span>
            <span className="text-xs font-mono font-bold text-neutral-900 dark:text-neutral-100">
              {activeParam === 'price' && `$${currentBook.price.toFixed(2)}`}
              {activeParam === 'pageCount' && `${currentBook.pageCount} pages`}
              {activeParam === 'releaseMonth' && `${MONTH_NAMES[currentBook.releaseMonth - 1]}`}
              {activeParam === 'marketingBudgetTier' && `Tier ${currentBook.marketingBudgetTier} of 5`}
              {activeParam === 'authorFollowers' && `${currentBook.authorFollowers.toLocaleString()} followers`}
            </span>
          </div>

          {activeParam === 'price' && (
            <input
              type="range"
              min="4.99"
              max="34.99"
              step="0.5"
              value={currentBook.price}
              onChange={(e) => handlePriceChange(parseFloat(e.target.value))}
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
          )}

          {activeParam === 'pageCount' && (
            <input
              type="range"
              min="180"
              max="800"
              step="10"
              value={currentBook.pageCount}
              onChange={(e) => handlePageChange(parseInt(e.target.value, 10))}
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
          )}

          {activeParam === 'releaseMonth' && (
            <input
              type="range"
              min="1"
              max="12"
              step="1"
              value={currentBook.releaseMonth}
              onChange={(e) => handleMonthChange(parseInt(e.target.value, 10))}
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
          )}

          {activeParam === 'marketingBudgetTier' && (
            <input
              type="range"
              min="1"
              max="5"
              step="1"
              value={currentBook.marketingBudgetTier}
              onChange={(e) => handleMarketingChange(parseInt(e.target.value, 10))}
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
          )}

          {activeParam === 'authorFollowers' && (
            <input
              type="range"
              min="0"
              max="500000"
              step="5000"
              value={currentBook.authorFollowers}
              onChange={(e) => handleFollowersChange(parseInt(e.target.value, 10))}
              className="w-full h-2 bg-neutral-200 dark:bg-neutral-700 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
          )}

          <div className="flex justify-between text-[11px] text-neutral-400 font-mono mt-2">
            <span>Minimum</span>
            <span>Slide to test elasticity</span>
            <span>Maximum</span>
          </div>
        </div>

        {/* Actionable Model Insight */}
        <div className="p-4 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800 flex flex-col justify-between">
          <div>
            <div className="flex items-center gap-1.5 text-xs font-semibold text-neutral-700 dark:text-neutral-300 mb-1">
              <Zap className="w-4 h-4 text-amber-500" />
              <span>Optimization Recommendation</span>
            </div>
            <p className="text-xs text-neutral-600 dark:text-neutral-400 leading-relaxed">
              {deltaFromOptimal > 1.0 ? (
                <>
                  Moving from current <strong className="text-neutral-900 dark:text-neutral-100">{currentPoint.label}</strong> to optimal <strong className="text-emerald-600 dark:text-emerald-400">{optimalPoint.label}</strong> projects an estimated{' '}
                  <span className="font-mono font-bold text-emerald-600 dark:text-emerald-400">
                    +{deltaFromOptimal.toFixed(1)} points
                  </span>{' '}
                  increase in model popularity.
                </>
              ) : (
                <>
                  Your current setting of <strong className="text-emerald-600 dark:text-emerald-400">{currentPoint.label}</strong> is already positioned near the optimum efficiency peak for {currentBook.genre}.
                </>
              )}
            </p>
          </div>

          <div className="mt-3 pt-3 border-t border-neutral-100 dark:border-neutral-800 flex items-center justify-between text-xs">
            <span className="text-neutral-500">Predicted Score at Peak:</span>
            <span className="font-mono font-bold text-emerald-600 dark:text-emerald-400">
              {optimalPoint.popularity.toFixed(1)} / 100
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};
