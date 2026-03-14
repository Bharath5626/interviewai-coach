// Card container component

import React, { ReactNode } from 'react';
import { clsx } from 'clsx';

interface CardProps {
  children: ReactNode;
  className?: string;
  hoverable?: boolean;
  onClick?: () => void;
}

const Card: React.FC<CardProps> = ({ children, className, hoverable = false, onClick }) => {
  return (
    <div
      className={clsx(
        'bg-white border border-neutral-200 rounded-2xl shadow-md p-8',
        hoverable && 'hover:shadow-lg transition-shadow cursor-pointer',
        className
      )}
      onClick={onClick}
    >
      {children}
    </div>
  );
};

export default Card;
