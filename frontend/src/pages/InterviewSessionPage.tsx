// InterviewSessionPage - live interview recording with questions

import React, { useState, useEffect, useCallback } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { interviewService } from '../services/interviewService';
import { analysisService } from '../services/analysisService';
import { useTimer } from '../hooks/useTimer';
import VideoRecorder from '../components/VideoRecorder';
import QuestionDisplay from '../components/QuestionDisplay';
import Timer from '../components/Timer';
import Button from '../components/Button';
import Loading from '../components/Loading';
import Modal from '../components/Modal';
import { ArrowRight, CheckCircle, AlertCircle } from 'lucide-react';
import toast from 'react-hot-toast';

interface SessionQuestion {
  question_id: string;
  question_text: string;
  category?: string;
  difficulty?: string;
}

const InterviewSessionPage: React.FC = () => {
  const { sessionId } = useParams<{ sessionId: string }>();
  const navigate = useNavigate();

  const [questions, setQuestions] = useState<SessionQuestion[]>([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [showConfirmEnd, setShowConfirmEnd] = useState(false);
  const [sessionComplete, setSessionComplete] = useState(false);

  const timePerQuestion = 300; // 5 minutes
  const { timeLeft, start, reset } = useTimer(timePerQuestion);

  // Fetch session details
  useEffect(() => {
    const fetchSession = async () => {
      if (!sessionId) return;
      try {
        const res = await interviewService.getStatus(sessionId);
        const session = res.session;
        if (session?.questions) {
          setQuestions(
            session.questions.map((q: any) => ({
              question_id: q.question_id || q._id || q.id,
              question_text: q.question_text || q.text || q.question,
              category: q.category,
              difficulty: q.difficulty,
            }))
          );
          // Find the first unanswered question
          const answeredCount = session.current_question_index || 0;
          setCurrentIndex(Math.min(answeredCount, session.questions.length - 1));
        }
      } catch (err) {
        toast.error('Failed to load interview session');
        navigate('/dashboard');
      } finally {
        setLoading(false);
      }
    };
    fetchSession();
  }, [sessionId, navigate]);

  // Start timer when question loads
  useEffect(() => {
    if (questions.length > 0 && !sessionComplete) {
      reset();
      start();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentIndex, questions.length]);

  const handleRecordingComplete = useCallback(
    async (blob: Blob) => {
      if (!sessionId || !questions[currentIndex]) return;

      setUploading(true);
      try {
        await interviewService.uploadAnswer(sessionId, currentIndex, blob);
        toast.success(`Answer ${currentIndex + 1} uploaded!`);

        if (currentIndex + 1 < questions.length) {
          setCurrentIndex((prev) => prev + 1);
        } else {
          setSessionComplete(true);
          toast.success('All questions answered! Processing your results...');
          // Trigger analysis
          try {
            await analysisService.triggerAnalysis(sessionId);
          } catch {
            // Analysis will be triggered later
          }
        }
      } catch (err: any) {
        toast.error(err?.response?.data?.detail || 'Failed to upload answer');
      } finally {
        setUploading(false);
      }
    },
    [sessionId, currentIndex, questions]
  );

  const handleEndSession = () => {
    setShowConfirmEnd(true);
  };

  const confirmEndSession = async () => {
    setShowConfirmEnd(false);
    setSessionComplete(true);
    if (sessionId) {
      try {
        await analysisService.triggerAnalysis(sessionId);
      } catch {
        // Analysis trigger is best-effort
      }
    }
    toast.success('Session ended. Processing your results...');
  };

  if (loading) {
    return <Loading fullScreen text="Loading interview session..." />;
  }

  if (sessionComplete) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-16 text-center">
        <div className="w-20 h-20 bg-green-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
          <CheckCircle className="w-10 h-10 text-green-600" />
        </div>
        <h1 className="text-3xl font-bold text-neutral-900 mb-2">Interview Complete!</h1>
        <p className="text-neutral-600 mb-8">
          Your responses are being analyzed by our AI. This may take a few minutes.
        </p>
        <div className="flex justify-center space-x-4">
          <Button onClick={() => navigate(`/results/${sessionId}`)}>
            View Results <ArrowRight className="w-4 h-4 ml-2" />
          </Button>
          <Button variant="outline" onClick={() => navigate('/dashboard')}>
            Back to Dashboard
          </Button>
        </div>
      </div>
    );
  }

  const currentQuestion = questions[currentIndex];

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 mt-4 mb-12">
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-xl font-bold text-neutral-900">Interview Session</h1>
        <div className="flex items-center space-x-3">
          <Timer timeLeft={timeLeft} totalTime={timePerQuestion} />
          <Button variant="outline" size="sm" onClick={handleEndSession}>
            End Session
          </Button>
        </div>
      </div>

      {/* Question */}
      {currentQuestion && (
        <QuestionDisplay
          questionNumber={currentIndex + 1}
          totalQuestions={questions.length}
          question={currentQuestion.question_text}
          category={currentQuestion.category}
          difficulty={currentQuestion.difficulty}
        />
      )}

      {/* Video Recorder */}
      <div className="mt-6">
        {uploading ? (
          <div className="text-center py-12">
            <Loading text="Uploading your answer..." />
          </div>
        ) : (
          <VideoRecorder
            onRecordingComplete={handleRecordingComplete}
            maxDuration={timePerQuestion}
            disabled={uploading}
          />
        )}
      </div>

      {/* Skip / Next */}
      <div className="flex justify-between items-center mt-6">
        <p className="text-sm text-neutral-500">
          Record your answer and stop when finished. It will be automatically uploaded.
        </p>
        {currentIndex + 1 < questions.length && (
          <Button
            variant="outline"
            size="sm"
            onClick={() => setCurrentIndex((prev) => prev + 1)}
          >
            Skip Question <ArrowRight className="w-4 h-4 ml-1" />
          </Button>
        )}
      </div>

      {/* Confirm End Modal */}
      <Modal
        isOpen={showConfirmEnd}
        onClose={() => setShowConfirmEnd(false)}
        title="End Interview?"
        size="sm"
      >
        <div className="space-y-4">
          <div className="flex items-start space-x-3">
            <AlertCircle className="w-5 h-5 text-yellow-500 mt-0.5" />
            <p className="text-neutral-600 text-sm">
              You have answered {currentIndex} of {questions.length} questions. 
              Are you sure you want to end the session? Unanswered questions will not be scored.
            </p>
          </div>
          <div className="flex justify-end space-x-3">
            <Button variant="outline" size="sm" onClick={() => setShowConfirmEnd(false)}>
              Continue
            </Button>
            <Button variant="danger" size="sm" onClick={confirmEndSession}>
              End Session
            </Button>
          </div>
        </div>
      </Modal>
    </div>
  );
};

export default InterviewSessionPage;
