// HistoryPage - list of past interview sessions with filtering

import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { dashboardService } from '../services/dashboardService';
import { Calendar, ChevronLeft, ChevronRight, Video, BarChart3 } from 'lucide-react';
import Card from '../components/Card';
import Button from '../components/Button';
import Loading from '../components/Loading';

const HistoryPage: React.FC = () => {
  const navigate = useNavigate();
  const [sessions, setSessions] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const limit = 10;

  const fetchHistory = async (p: number) => {
    setLoading(true);
    try {
      const res = await dashboardService.getHistory(p, limit);
      setSessions(res.history || []);
      setTotalPages(res.total_pages || 1);
    } catch (err) {
      console.error('Failed to load history:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchHistory(page);
  }, [page]);

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'text-green-600 bg-green-50';
    if (score >= 60) return 'text-yellow-600 bg-yellow-50';
    if (score >= 40) return 'text-orange-600 bg-orange-50';
    return 'text-red-600 bg-red-50';
  };

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 mt-4 mb-12">
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold text-neutral-900">Interview History</h1>
          <p className="text-neutral-600 mt-1">Review your past interview sessions</p>
        </div>
      </div>

      {loading ? (
        <Loading text="Loading history..." />
      ) : sessions.length === 0 ? (
        <Card>
          <div className="text-center py-6">
            <Video className="w-12 h-12 text-neutral-300 mx-auto mb-4" />
            <h3 className="text-lg font-semibold text-neutral-900 mb-2">No Sessions Yet</h3>
            <p className="text-neutral-500 mb-4">Start your first interview to see your history here.</p>
            <Button onClick={() => navigate('/interview/setup')}>Start Interview</Button>
          </div>
        </Card>
      ) : (
        <>
          <div className="space-y-3">
            {sessions.map((session: any) => {
              const score = session.overall_score;
              const date = new Date(session.created_at);
              return (
                <Card
                  key={session._id || session.id}
                  hoverable
                  className="cursor-pointer"
                  onClick={() => navigate(`/results/${session._id || session.id}`)}
                >
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-4">
                      <div className="w-10 h-10 bg-primary-100 rounded-lg flex items-center justify-center">
                        <Video className="w-5 h-5 text-primary-600" />
                      </div>
                      <div>
                        <p className="font-medium text-neutral-900">
                          {session.interview_type
                            ? `${session.interview_type.charAt(0).toUpperCase() + session.interview_type.slice(1)} Interview`
                            : 'Interview Session'}
                        </p>
                        <div className="flex items-center space-x-3 text-sm text-neutral-500 mt-0.5">
                          <span className="flex items-center">
                            <Calendar className="w-3 h-3 mr-1" />
                            {date.toLocaleDateString()}
                          </span>
                          <span>{session.questions_answered || 0} questions</span>
                          {session.difficulty && (
                            <span className="capitalize">{session.difficulty}</span>
                          )}
                        </div>
                      </div>
                    </div>
                    <div className="text-right">
                      {score != null ? (
                        <span
                          className={`inline-flex items-center px-3 py-1 rounded-full text-sm font-bold ${getScoreColor(
                            score
                          )}`}
                        >
                          <BarChart3 className="w-3 h-3 mr-1" />
                          {Math.round(score)}%
                        </span>
                      ) : (
                        <span className="text-sm text-neutral-400">Pending</span>
                      )}
                    </div>
                  </div>
                </Card>
              );
            })}
          </div>

          {/* Pagination */}
          {totalPages > 1 && (
            <div className="flex items-center justify-center space-x-4 mt-8">
              <Button
                variant="outline"
                size="sm"
                disabled={page <= 1}
                onClick={() => setPage((p) => p - 1)}
              >
                <ChevronLeft className="w-4 h-4" />
              </Button>
              <span className="text-sm text-neutral-600">
                Page {page} of {totalPages}
              </span>
              <Button
                variant="outline"
                size="sm"
                disabled={page >= totalPages}
                onClick={() => setPage((p) => p + 1)}
              >
                <ChevronRight className="w-4 h-4" />
              </Button>
            </div>
          )}
        </>
      )}
    </div>
  );
};

export default HistoryPage;
