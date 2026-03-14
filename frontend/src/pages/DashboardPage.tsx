import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Video, 
  Clock, 
  TrendingUp, 
  ChevronRight, 
  Play 
} from 'lucide-react';
import { useAuth } from '../hooks/useAuth';
import { dashboardService } from '../services/dashboardService';
import Card from '../components/Card';
import Button from '../components/Button';
import ProgressBar from '../components/ProgressBar';
import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler,
} from 'chart.js';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
);

const DashboardPage: React.FC = () => {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [stats, setStats] = useState<any>(null);
  const [progress, setProgress] = useState<any>(null);
  const [history, setHistory] = useState<any[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        const [statsRes, progressRes, historyRes] = await Promise.all([
          dashboardService.getStats(),
          dashboardService.getProgress(),
          dashboardService.getHistory(1, 5),
        ]);

        // FIX: Access properties directly from the response object
        setStats(statsRes.stats);
        setProgress(progressRes.progress);
        setHistory(historyRes.history || []);
      } catch (err) {
        console.error('Failed to load dashboard:', err);
      } finally {
        setIsLoading(false);
      }
    };

    fetchDashboardData();
  }, []);

  const statCards = [
    {
      label: 'Total Sessions',
      value: stats?.total_sessions || 0,
      icon: Video,
      color: 'bg-primary-100 text-primary-600',
    },
    {
      label: 'Practice Time',
      value: stats?.total_practice_time 
        ? `${Math.round(stats.total_practice_time / 60)}m` 
        : '0m',
      icon: Clock,
      color: 'bg-yellow-100 text-yellow-600',
    },
    {
      label: 'Avg. Score',
      value: stats?.average_score ? `${Math.round(stats.average_score)}%` : '0%',
      icon: TrendingUp,
      color: 'bg-green-100 text-green-600',
    },
  ];

  const chartData = progress?.scores && progress.scores.length > 0
    ? {
        labels: progress.scores.map((_: any, i: number) => `Session ${i + 1}`),
        datasets: [
          {
            label: 'Overall Score',
            data: progress.scores.map((s: any) => s.overall_score || 0),
            borderColor: '#2563EB',
            backgroundColor: 'rgba(37, 99, 235, 0.1)',
            fill: true,
            tension: 0.4,
          },
        ],
      }
    : null;

  if (isLoading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="spinner" />
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 mt-4 mb-12 space-y-8 animate-fade-in">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-neutral-900">
            {/* FIX: Simplified user name access */}
            Welcome back, {user?.first_name || 'User'}!
          </h1>
          <p className="text-neutral-600 mt-1">Track your progress and start practicing.</p>
        </div>
        <Button onClick={() => navigate('/interview/setup')}>
          <Play className="w-4 h-4 mr-2" /> New Interview
        </Button>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {statCards.map((stat, i) => (
          <Card key={i}>
            <div className="flex items-center gap-4">
              <div className={`p-3 rounded-lg ${stat.color}`}>
                <stat.icon className="w-6 h-6" />
              </div>
              <div>
                <p className="text-sm font-medium text-neutral-500">{stat.label}</p>
                <p className="text-2xl font-bold text-neutral-900">{stat.value}</p>
              </div>
            </div>
          </Card>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Performance Chart */}
        <div className="lg:col-span-2">
          <Card className="h-full">
            <h2 className="text-lg font-semibold mb-6">Performance Trend</h2>
            <div className="h-[300px] w-full">
              {chartData ? (
                <Line 
                  data={chartData} 
                  options={{ 
                    responsive: true, 
                    maintainAspectRatio: false,
                    plugins: { legend: { display: false } } 
                  }} 
                />
              ) : (
                <div className="h-full flex items-center justify-center bg-neutral-50 rounded-lg border-2 border-dashed border-neutral-200">
                  <p className="text-neutral-500">Complete more sessions to see your progress.</p>
                </div>
              )}
            </div>
          </Card>
        </div>

        {/* Skill Breakdown */}
        <div>
          <Card className="h-full">
            <h2 className="text-lg font-semibold mb-6">Skill Breakdown</h2>
            <div className="space-y-6">
              <ProgressBar
                label="Speech Clarity"
                value={progress?.avg_speech_score || 0}
                color={progress?.avg_speech_score >= 70 ? 'green' : 'yellow'}
              />
              <ProgressBar
                label="Body Language"
                value={progress?.avg_visual_score || 0}
                color={progress?.avg_visual_score >= 70 ? 'green' : 'yellow'}
              />
              <ProgressBar
                label="Content Quality"
                value={progress?.avg_content_score || 0}
                color={progress?.avg_content_score >= 70 ? 'green' : 'yellow'}
              />
              <ProgressBar
                label="Confidence"
                value={progress?.avg_confidence_score || 0}
                color={progress?.avg_confidence_score >= 70 ? 'green' : 'yellow'}
              />
            </div>
          </Card>
        </div>
      </div>

      {/* Recent History */}
      <div className="space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="text-xl font-bold text-neutral-900">Recent Sessions</h2>
          <Button variant="outline" size="sm" onClick={() => navigate('/history')}>
            View all <ChevronRight className="w-4 h-4 ml-1" />
          </Button>
        </div>
        
        <div className="space-y-3">
          {history.length > 0 ? (
            history.map((session: any) => (
              // FIX: Removed invalid 'hover' prop
              <Card key={session._id || session.id} className="hover:border-primary-300 transition-colors cursor-pointer" onClick={() => navigate(`/results/${session._id || session.id}`)}>
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-4">
                    <div className="w-10 h-10 rounded-full bg-primary-50 flex items-center justify-center text-primary-600 font-bold">
                      {session.overall_score || '?'}
                    </div>
                    <div>
                      <h3 className="font-medium text-neutral-900 capitalize">
                        {session.interview_type} Interview
                      </h3>
                      <p className="text-xs text-neutral-500">
                        {new Date(session.created_at).toLocaleDateString()} • {session.difficulty}
                      </p>
                    </div>
                  </div>
                  <ChevronRight className="w-5 h-5 text-neutral-400" />
                </div>
              </Card>
            ))
          ) : (
            <div className="text-center py-12 bg-white rounded-2xl border border-neutral-200 shadow-md">
              <p className="text-neutral-500">No sessions recorded yet.</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default DashboardPage;