// ResultsPage - displays interview analysis results and feedback

import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { analysisService } from '../services/analysisService';
import { AnalysisResult, QuestionAnalysis } from '../types/analysis';
import ScoreCard from '../components/ScoreCard';
import Card from '../components/Card';
import Loading from '../components/Loading';
import ProgressBar from '../components/ProgressBar';
import ChartComponent from '../components/Chart';
import Button from '../components/Button';
import { ArrowLeft, Download, RefreshCw, MessageSquare, Eye, Mic, Brain } from 'lucide-react';
import toast from 'react-hot-toast';

const ResultsPage: React.FC = () => {
  const { sessionId } = useParams<{ sessionId: string }>();
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);

  const fetchResults = async () => {
    if (!sessionId) return;
    try {
      const res = await analysisService.getAnalysis(sessionId);
      setResult(res.analysis);
      if (res.analysis?.status === 'processing') {
        setAnalyzing(true);
      } else {
        setAnalyzing(false);
      }
    } catch (err: any) {
      if (err?.response?.status === 404) {
        setAnalyzing(true);
      } else {
        toast.error('Failed to load results');
      }
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchResults();
  }, [sessionId]);

  // Poll if still analyzing
  useEffect(() => {
    if (!analyzing) return;
    const interval = setInterval(fetchResults, 10000);
    return () => clearInterval(interval);
  }, [analyzing]);

  if (loading) {
    return <Loading fullScreen text="Loading results..." />;
  }

  if (analyzing || !result) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-16 text-center">
        <Loading size="lg" />
        <h2 className="text-xl font-bold text-neutral-900 mt-6 mb-2">Analyzing Your Interview</h2>
        <p className="text-neutral-600 mb-6">
          Our AI is reviewing your responses. This typically takes 1-3 minutes.
        </p>
        <Button variant="outline" onClick={fetchResults}>
          <RefreshCw className="w-4 h-4 mr-2" /> Check Status
        </Button>
      </div>
    );
  }

  const overallScore = result.overall_score || 0;

  const radarData = {
    labels: ['Speech', 'Visual', 'Content', 'Emotion', 'Confidence'],
    datasets: [
      {
        label: 'Your Scores',
        data: [
          result.overall_speech_score || 0,
          result.overall_visual_score || 0,
          result.overall_content_score || 0,
          result.overall_emotion_score || 0,
          result.overall_score || 0,
        ],
        backgroundColor: 'rgba(37, 99, 235, 0.2)',
        borderColor: '#2563EB',
        borderWidth: 2,
        pointBackgroundColor: '#2563EB',
      },
    ],
  };

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 mt-4 mb-12">
      {/* Header */}
      <div className="flex items-center justify-between mb-8">
        <div className="flex items-center space-x-4">
          <Link to="/dashboard">
            <Button variant="outline" size="sm">
              <ArrowLeft className="w-4 h-4 mr-1" /> Back
            </Button>
          </Link>
          <div>
            <h1 className="text-3xl font-bold text-neutral-900">Interview Results</h1>
            <p className="text-neutral-500 text-sm">Session {sessionId?.slice(0, 8)}...</p>
          </div>
        </div>
      </div>

      {/* Overall Score */}
      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6 mb-8">
        <Card className="lg:col-span-1 flex items-center justify-center">
          <ScoreCard label="Overall Score" score={overallScore} size="lg" />
        </Card>

        <div className="lg:col-span-3 grid grid-cols-2 sm:grid-cols-4 gap-4">
          <Card>
            <div className="text-center">
              <Mic className="w-6 h-6 text-primary-500 mx-auto mb-2" />
              <ScoreCard
                label="Speech"
                score={result.overall_speech_score || 0}
                size="sm"
              />
            </div>
          </Card>
          <Card>
            <div className="text-center">
              <Eye className="w-6 h-6 text-green-500 mx-auto mb-2" />
              <ScoreCard
                label="Visual"
                score={result.overall_visual_score || 0}
                size="sm"
              />
            </div>
          </Card>
          <Card>
            <div className="text-center">
              <Brain className="w-6 h-6 text-purple-500 mx-auto mb-2" />
              <ScoreCard
                label="Content"
                score={result.overall_content_score || 0}
                size="sm"
              />
            </div>
          </Card>
          <Card>
            <div className="text-center">
              <MessageSquare className="w-6 h-6 text-yellow-500 mx-auto mb-2" />
              <ScoreCard
                label="Emotion"
                score={result.overall_emotion_score || 0}
                size="sm"
              />
            </div>
          </Card>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        {/* Radar Chart */}
        <Card>
          <h2 className="text-lg font-semibold text-neutral-900 mb-4">Skills Breakdown</h2>
          <ChartComponent type="radar" data={radarData} height={300} />
        </Card>

        {/* Detailed Metrics */}
        <Card>
          <h2 className="text-lg font-semibold text-neutral-900 mb-4">Detailed Metrics</h2>
          <div className="space-y-4">
            {result.questions_analysis?.[0]?.speech_metrics && (
              <>
                <ProgressBar
                  label="Speech Pace"
                  value={Math.min(100, (result.questions_analysis[0].speech_metrics.words_per_minute || 0) / 1.8)}
                  color="primary"
                />
                <ProgressBar
                  label="Filler Words (fewer = better)"
                  value={Math.max(0, 100 - (result.questions_analysis[0].speech_metrics.filler_word_count || 0) * 5)}
                  color={result.questions_analysis[0].speech_metrics.filler_word_count > 10 ? 'red' : 'green'}
                />
              </>
            )}
            {result.questions_analysis?.[0]?.visual_metrics && (
              <>
                <ProgressBar
                  label="Eye Contact"
                  value={result.questions_analysis[0].visual_metrics.eye_contact_percentage || 0}
                  color={result.questions_analysis[0].visual_metrics.eye_contact_percentage >= 60 ? 'green' : 'yellow'}
                />
                <ProgressBar
                  label="Posture"
                  value={result.questions_analysis[0].visual_metrics.posture_score || 0}
                  color={result.questions_analysis[0].visual_metrics.posture_score >= 60 ? 'green' : 'yellow'}
                />
              </>
            )}
          </div>
        </Card>
      </div>

      {/* Question-by-Question Analysis */}
      {result.questions_analysis && result.questions_analysis.length > 0 && (
        <div className="space-y-4">
          <h2 className="text-lg font-semibold text-neutral-900">Question-by-Question Feedback</h2>
          {result.questions_analysis.map((qa: QuestionAnalysis, idx: number) => (
            <Card key={idx}>
              <div className="space-y-3">
                <div className="flex items-start justify-between">
                  <div>
                    <span className="text-xs font-medium text-primary-600">
                      Question {idx + 1}
                    </span>
                    <p className="font-medium text-neutral-900 mt-1">{qa.question_text}</p>
                  </div>
                  <span
                    className={`text-lg font-bold ${
                      (qa.question_score || 0) >= 70
                        ? 'text-green-600'
                        : (qa.question_score || 0) >= 50
                        ? 'text-yellow-600'
                        : 'text-red-600'
                    }`}
                  >
                    {qa.question_score || 0}%
                  </span>
                </div>
                {qa.feedback_summary && (
                  <p className="text-sm text-neutral-600 bg-neutral-50 rounded-lg p-3">
                    {qa.feedback_summary}
                  </p>
                )}
                {qa.content_metrics?.strengths && qa.content_metrics.strengths.length > 0 && (
                  <div>
                    <p className="text-xs font-medium text-green-600 mb-1">Strengths:</p>
                    <ul className="text-sm text-neutral-600 list-disc list-inside space-y-0.5">
                      {qa.content_metrics.strengths.map((s: string, i: number) => (
                        <li key={i}>{s}</li>
                      ))}
                    </ul>
                  </div>
                )}
                {qa.content_metrics?.improvements && qa.content_metrics.improvements.length > 0 && (
                  <div>
                    <p className="text-xs font-medium text-yellow-600 mb-1">Areas for Improvement:</p>
                    <ul className="text-sm text-neutral-600 list-disc list-inside space-y-0.5">
                      {qa.content_metrics.improvements.map((s: string, i: number) => (
                        <li key={i}>{s}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            </Card>
          ))}
        </div>
      )}

      {/* Navigation */}
      <div className="flex justify-between mt-8">
        <Link to="/dashboard">
          <Button variant="outline">
            <ArrowLeft className="w-4 h-4 mr-2" /> Dashboard
          </Button>
        </Link>
        <Link to="/interview/setup">
          <Button>Practice Again</Button>
        </Link>
      </div>
    </div>
  );
};

export default ResultsPage;
