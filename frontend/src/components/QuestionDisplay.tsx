// QuestionDisplay - shows current interview question

import React from 'react';
import { HelpCircle, Clock, Tag } from 'lucide-react';

interface QuestionDisplayProps {
  questionNumber: number;
  totalQuestions: number;
  question: string;
  category?: string;
  difficulty?: string;
  timeLimit?: number;
}

const QuestionDisplay: React.FC<QuestionDisplayProps> = ({
  questionNumber,
  totalQuestions,
  question,
  category,
  difficulty,
  timeLimit,
}) => {
  const difficultyColor: Record<string, string> = {
    easy: 'bg-green-100 text-green-700',
    medium: 'bg-yellow-100 text-yellow-700',
    hard: 'bg-red-100 text-red-700',
  };

  return (
    <div className="bg-white rounded-2xl shadow-md border border-neutral-200 p-8 space-y-4">
      <div className="flex items-center justify-between">
        <span className="text-sm font-medium text-primary-600">
          Question {questionNumber} of {totalQuestions}
        </span>
        <div className="flex items-center space-x-2">
          {category && (
            <span className="flex items-center text-xs bg-neutral-100 text-neutral-600 px-2 py-1 rounded-full">
              <Tag className="w-3 h-3 mr-1" /> {category}
            </span>
          )}
          {difficulty && (
            <span
              className={`text-xs px-2 py-1 rounded-full ${
                difficultyColor[difficulty.toLowerCase()] || 'bg-neutral-100 text-neutral-600'
              }`}
            >
              {difficulty}
            </span>
          )}
          {timeLimit && (
            <span className="flex items-center text-xs text-neutral-500">
              <Clock className="w-3 h-3 mr-1" /> {Math.floor(timeLimit / 60)}m
            </span>
          )}
        </div>
      </div>

      <div className="w-full bg-neutral-200 rounded-full h-1.5">
        <div
          className="bg-primary-600 h-1.5 rounded-full transition-all duration-300"
          style={{ width: `${(questionNumber / totalQuestions) * 100}%` }}
        />
      </div>

      <div className="flex items-start space-x-3">
        <HelpCircle className="w-5 h-5 text-primary-500 mt-0.5 flex-shrink-0" />
        <p className="text-lg font-medium text-neutral-800 leading-relaxed">{question}</p>
      </div>
    </div>
  );
};

export default QuestionDisplay;
