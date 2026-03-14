// Chart - wrapper around Chart.js for interview analytics

import React, { useRef, useEffect } from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  ArcElement,
  RadialLinearScale,
  Title,
  Tooltip,
  Legend,
  Filler,
  ChartData,
  ChartOptions,
} from 'chart.js';
import { Line, Bar, Doughnut, Radar } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  ArcElement,
  RadialLinearScale,
  Title,
  Tooltip,
  Legend,
  Filler
);

type ChartType = 'line' | 'bar' | 'doughnut' | 'radar';

interface ChartComponentProps {
  type: ChartType;
  data: ChartData<any>;
  options?: ChartOptions<any>;
  height?: number;
  className?: string;
}

const defaultOptions: ChartOptions<any> = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'bottom' as const,
      labels: {
        padding: 16,
        usePointStyle: true,
        font: { size: 12 },
      },
    },
  },
};

const ChartComponent: React.FC<ChartComponentProps> = ({
  type,
  data,
  options = {},
  height = 300,
  className = '',
}) => {
  const mergedOptions = { ...defaultOptions, ...options };

  const chartMap: Record<ChartType, React.ComponentType<any>> = {
    line: Line,
    bar: Bar,
    doughnut: Doughnut,
    radar: Radar,
  };

  const ChartElement = chartMap[type];

  return (
    <div className={`relative ${className}`} style={{ height }}>
      <ChartElement data={data} options={mergedOptions} />
    </div>
  );
};

export default ChartComponent;
