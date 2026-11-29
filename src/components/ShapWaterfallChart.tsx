import React, { useState } from 'react';
import { HelpCircle, ChevronRight, ArrowUpRight, ArrowDownRight, Layers } from 'lucide-react';
import { ShapContribution } from '../types/book';

interface ShapWaterfallChartProps {
  contributions: ShapContribution[];
  baseScore: number;
  finalScore: number;
}

export const ShapWaterfallChart: React.FC<ShapWaterfallChartProps> = ({
  contributions,
  baseScore,
  finalScore,
}) => {
  const [selectedFeature, setSelectedFeature] = useState<ShapContribution | null>(null);

  // Sort contributions by absolute impact descending
  const sorted = [...contributions].sort((a, b) => Math.abs(b.impact) - Math.abs(a.impact));

  // Max absolute impact for proportional bar widths
  const maxImpact = Math.max(...contributions.map((c) => Math.abs(c.impact)), 12);

  return (
    <div className="p-5 bg-white dark:bg-neutral-900 rounded-xl border border-neutral-200 dark:border-neutral-800">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between pb-4 border-b border-neutral-100 dark:border-neutral-800 gap-2">
        <div>
          <div className="flex items-center gap-2">
            <Layers className="w-4 h-4 text-neutral-700 dark:text-neutral-300" />
            <h3 className="text-sm font-bold text-neutral-900 dark:text-neutral-100">
              SHAP Feature Attribution &amp; Explainability (XAI)
            </h3>
          </div>
          <p className="text-xs text-neutral-500 dark:text-neutral-400 mt-0.5">
            Exact additive decomposition of how each model feature pushed or dragged the popularity prediction.
          </p>
        </div>

        <div className="flex items-center gap-4 text-xs font-mono shrink-0">
          <div className="text-neutral-500 dark:text-neutral-400">
            Base Prior: <span className="font-bold text-neutral-900 dark:text-neutral-100">{baseScore.toFixed(1)}</span>
          </div>
          <ChevronRight className="w-3.5 h-3.5 text-neutral-400" />
          <div className="text-neutral-500 dark:text-neutral-400">
            Final ML Output: <span className="font-bold text-neutral-900 dark:text-neutral-100">{finalScore.toFixed(1)}</span>
          </div>
        </div>
      </div>

      {/* Waterfall Table / Bar Rows */}
      <div className="mt-4 space-y-2">
        {sorted.map((item) => {
          const isPositive = item.impact >= 0;
          const barWidthPercent = Math.min((Math.abs(item.impact) / maxImpact) * 100, 100);

          return (
            <div
              key={item.featureKey}
              onClick={() => setSelectedFeature(selectedFeature?.featureKey === item.featureKey ? null : item)}
              className={`p-2.5 rounded-lg border transition-all cursor-pointer ${
                selectedFeature?.featureKey === item.featureKey
                  ? 'bg-neutral-50 dark:bg-neutral-800/80 border-neutral-300 dark:border-neutral-700'
                  : 'bg-transparent border-transparent hover:bg-neutral-50 dark:hover:bg-neutral-800/40'
              }`}
            >
              <div className="grid grid-cols-1 md:grid-cols-12 gap-2 items-center text-xs">
                {/* Feature Label & Value */}
                <div className="md:col-span-4 flex items-center justify-between">
                  <div>
                    <span className="font-medium text-neutral-800 dark:text-neutral-200">
                      {item.displayName}
                    </span>
                    <div className="text-[11px] text-neutral-500 dark:text-neutral-400 font-mono">
                      {item.rawDisplayValue}
                    </div>
                  </div>
                </div>

                {/* Waterfall Visual Bar */}
                <div className="md:col-span-6 flex items-center">
                  <div className="w-full flex items-center h-5 bg-neutral-100 dark:bg-neutral-800/60 rounded px-1 relative">
                    {/* Center Zero Line */}
                    <div className="absolute left-1/2 top-0 bottom-0 w-[1px] bg-neutral-300 dark:bg-neutral-700" />

                    {/* Bar representation */}
                    <div className="w-1/2 flex justify-end pr-0.5">
                      {!isPositive && (
                        <div
                          className="h-3 bg-rose-500/80 rounded-l transition-all duration-300"
                          style={{ width: `${barWidthPercent}%` }}
                        />
                      )}
                    </div>
                    <div className="w-1/2 flex justify-start pl-0.5">
                      {isPositive && (
                        <div
                          className="h-3 bg-emerald-500/80 rounded-r transition-all duration-300"
                          style={{ width: `${barWidthPercent}%` }}
                        />
                      )}
                    </div>
                  </div>
                </div>

                {/* Numeric Impact points */}
                <div className="md:col-span-2 text-right font-mono font-semibold flex items-center justify-end gap-1">
                  {isPositive ? (
                    <>
                      <ArrowUpRight className="w-3.5 h-3.5 text-emerald-600" />
                      <span className="text-emerald-600 dark:text-emerald-400">
                        +{item.impact.toFixed(1)} pts
                      </span>
                    </>
                  ) : (
                    <>
                      <ArrowDownRight className="w-3.5 h-3.5 text-rose-600" />
                      <span className="text-rose-600 dark:text-rose-400">
                        {item.impact.toFixed(1)} pts
                      </span>
                    </>
                  )}
                </div>
              </div>

              {/* Expandable Explanation Drawer */}
              {selectedFeature?.featureKey === item.featureKey && (
                <div className="mt-2 pt-2 border-t border-neutral-200 dark:border-neutral-700 text-xs text-neutral-600 dark:text-neutral-300 flex items-start gap-2 bg-white dark:bg-neutral-900 p-2.5 rounded">
                  <HelpCircle className="w-4 h-4 text-neutral-400 shrink-0 mt-0.5" />
                  <div>
                    <span className="font-semibold text-neutral-900 dark:text-neutral-100">
                      Why the model weighed this:
                    </span>{' '}
                    {item.explanation}
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>

      <div className="mt-4 pt-3 border-t border-neutral-100 dark:border-neutral-800 text-[11px] text-neutral-500 flex items-center justify-between">
        <span>Click any feature row to inspect the data-science decision rationale.</span>
        <span className="font-mono">Formula: Base (46.5) + ∑(SHAP values) = Final Score</span>
      </div>
    </div>
  );
};
