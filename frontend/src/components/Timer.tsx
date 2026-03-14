// Timer - countdown timer display component

import React from 'react';
import { Clock } from 'lucide-react';
import { clsx } from 'clsx';

interface TimerProps {
  timeLeft: number; // seconds remaining
  totalTime: number;
  onTimeUp?: () => void;
}

const Timer: React.FC<TimerProps> = ({ timeLeft, totalTime }) => {
  const minutes = Math.floor(timeLeft / 60).toString().padStart(2, '0');
  const seconds = (timeLeft % 60).toString().padStart(2, '0');
  const percentage = (timeLeft / totalTime) * 100;
  const isWarning = timeLeft <= 30;
  const isDanger = timeLeft <= 10;

  return (
    <div
      className={clsx(
        'flex items-center space-x-2 px-3 py-2 rounded-lg font-mono text-sm transition-colors',
        {
          'bg-neutral-100 text-neutral-700': !isWarning,
          'bg-yellow-100 text-yellow-700': isWarning && !isDanger,
          'bg-red-100 text-red-700 animate-pulse': isDanger,
        }
      )}
    >
      <Clock className="w-4 h-4" />
      <span className="font-semibold">
        {minutes}:{seconds}
      </span>
      <div className="w-16 h-1.5 bg-neutral-200 rounded-full overflow-hidden">
        <div
          className={clsx('h-full rounded-full transition-all duration-1000', {
            'bg-primary-500': !isWarning,
            'bg-yellow-500': isWarning && !isDanger,
            'bg-red-500': isDanger,
          })}
          style={{ width: `${percentage}%` }}
        />
      </div>
    </div>
  );
};

export default Timer;
