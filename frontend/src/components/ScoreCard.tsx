// ScoreCard - displays a score with label, circular progress

import React from 'react';

interface ScoreCardProps {
  label: string;
  score: number; // 0-100
  description?: string;
  size?: 'sm' | 'md' | 'lg';
}

const ScoreCard: React.FC<ScoreCardProps> = ({ label, score, description, size = 'md' }) => {
  const getColor = (s: number) => {
    if (s >= 80) return { stroke: '#16a34a', text: 'text-green-600', bg: 'bg-green-50' };
    if (s >= 60) return { stroke: '#D97706', text: 'text-yellow-600', bg: 'bg-yellow-50' };
    if (s >= 40) return { stroke: '#2563EB', text: 'text-primary-600', bg: 'bg-primary-50' };
    return { stroke: '#DC2626', text: 'text-red-600', bg: 'bg-red-50' };
  };

  const dimensions = { sm: 80, md: 100, lg: 140 };
  const strokeWidths = { sm: 6, md: 8, lg: 10 };
  const fontSizes = { sm: 'text-lg', md: 'text-2xl', lg: 'text-3xl' };

  const dim = dimensions[size];
  const sw = strokeWidths[size];
  const radius = (dim - sw) / 2;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (score / 100) * circumference;
  const colors = getColor(score);

  return (
    <div className={`flex flex-col items-center p-4 rounded-2xl ${colors.bg} border border-neutral-200 shadow-sm`}>
      <svg width={dim} height={dim} className="-rotate-90">
        <circle
          cx={dim / 2}
          cy={dim / 2}
          r={radius}
          fill="none"
          stroke="#e5e7eb"
          strokeWidth={sw}
        />
        <circle
          cx={dim / 2}
          cy={dim / 2}
          r={radius}
          fill="none"
          stroke={colors.stroke}
          strokeWidth={sw}
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          strokeLinecap="round"
          className="transition-all duration-1000 ease-out"
        />
      </svg>
      <span className={`${fontSizes[size]} font-bold ${colors.text} -mt-${dim <= 80 ? 14 : dim <= 100 ? 16 : 20}`}>
        {Math.round(score)}
      </span>
      <span className="text-sm font-medium text-neutral-700 mt-1">{label}</span>
      {description && <span className="text-xs text-neutral-500 mt-0.5 text-center">{description}</span>}
    </div>
  );
};

export default ScoreCard;
