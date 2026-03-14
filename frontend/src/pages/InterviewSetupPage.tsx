// InterviewSetupPage - configure interview before starting

import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Settings, Play, BookOpen, Cpu, Users, Briefcase } from 'lucide-react';
import { interviewService } from '../services/interviewService';
import { questionService } from '../services/questionService';
import Button from '../components/Button';
import Card from '../components/Card';
import Loading from '../components/Loading';
import toast from 'react-hot-toast';

const interviewTypes = [
  { id: 'behavioral', label: 'Behavioral', icon: Users, description: 'STAR method questions about past experiences' },
  { id: 'technical', label: 'Technical', icon: Cpu, description: 'Coding, system design, and technical concepts' },
  { id: 'general', label: 'General', icon: Briefcase, description: 'Common interview questions for any role' },
  { id: 'situational', label: 'Situational', icon: BookOpen, description: 'Hypothetical scenario-based questions' },
];

const difficultyLevels = [
  { id: 'easy', label: 'Easy', color: 'bg-green-100 text-green-700 border-green-300' },
  { id: 'medium', label: 'Medium', color: 'bg-yellow-100 text-yellow-700 border-yellow-300' },
  { id: 'hard', label: 'Hard', color: 'bg-red-100 text-red-700 border-red-300' },
];

const questionCounts = [3, 5, 7, 10];

const InterviewSetupPage: React.FC = () => {
  const navigate = useNavigate();
  const [selectedType, setSelectedType] = useState('behavioral');
  const [selectedDifficulty, setSelectedDifficulty] = useState('medium');
  const [numQuestions, setNumQuestions] = useState(5);
  const [categories, setCategories] = useState<string[]>([]);
  const [selectedCategory, setSelectedCategory] = useState('');
  const [loading, setLoading] = useState(false);
  const [loadingCategories, setLoadingCategories] = useState(true);

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const res = await questionService.getCategories();
        setCategories(res.categories || []);
      } catch {
        // Categories are optional
      } finally {
        setLoadingCategories(false);
      }
    };
    fetchCategories();
  }, []);

  const handleStartInterview = async () => {
    setLoading(true);
    try {
      const res = await interviewService.startInterview({
        interview_type: selectedType,
        difficulty: selectedDifficulty,
        num_questions: numQuestions,
        target_role: selectedCategory || undefined,
      });
      const sessionId = res.session_id || res.session?.id;
      if (sessionId) {
        toast.success('Interview session started!');
        navigate(`/interview/session/${sessionId}`);
      } else {
        toast.error('Failed to create session');
      }
    } catch (err: any) {
      toast.error(err?.response?.data?.detail || 'Failed to start interview');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 mt-4 mb-12">
      <div className="text-center mb-8">
        <div className="w-16 h-16 bg-primary-100 rounded-2xl flex items-center justify-center mx-auto mb-4">
          <Settings className="w-8 h-8 text-primary-600" />
        </div>
        <h1 className="text-3xl font-bold text-neutral-900">Interview Setup</h1>
        <p className="text-neutral-600 mt-1">Customize your practice session</p>
      </div>

      <div className="space-y-6">
        {/* Interview Type */}
        <Card>
          <h2 className="text-lg font-semibold text-neutral-900 mb-4">Interview Type</h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            {interviewTypes.map((type) => (
              <button
                key={type.id}
                onClick={() => setSelectedType(type.id)}
                className={`flex items-start space-x-3 p-4 rounded-lg border-2 transition-all text-left ${
                  selectedType === type.id
                    ? 'border-primary-500 bg-primary-50'
                    : 'border-neutral-200 hover:border-neutral-300'
                }`}
              >
                <type.icon
                  className={`w-5 h-5 mt-0.5 ${
                    selectedType === type.id ? 'text-primary-600' : 'text-neutral-400'
                  }`}
                />
                <div>
                  <p className="font-medium text-neutral-900">{type.label}</p>
                  <p className="text-xs text-neutral-500 mt-0.5">{type.description}</p>
                </div>
              </button>
            ))}
          </div>
        </Card>

        {/* Difficulty */}
        <Card>
          <h2 className="text-lg font-semibold text-neutral-900 mb-4">Difficulty Level</h2>
          <div className="flex space-x-3">
            {difficultyLevels.map((level) => (
              <button
                key={level.id}
                onClick={() => setSelectedDifficulty(level.id)}
                className={`flex-1 py-3 rounded-lg border-2 font-medium transition-all ${
                  selectedDifficulty === level.id
                    ? `${level.color} border-current`
                    : 'border-neutral-200 text-neutral-600 hover:border-neutral-300'
                }`}
              >
                {level.label}
              </button>
            ))}
          </div>
        </Card>

        {/* Number of Questions */}
        <Card>
          <h2 className="text-lg font-semibold text-neutral-900 mb-4">Number of Questions</h2>
          <div className="flex space-x-3">
            {questionCounts.map((count) => (
              <button
                key={count}
                onClick={() => setNumQuestions(count)}
                className={`flex-1 py-3 rounded-lg border-2 font-medium transition-all ${
                  numQuestions === count
                    ? 'border-primary-500 bg-primary-50 text-primary-700'
                    : 'border-neutral-200 text-neutral-600 hover:border-neutral-300'
                }`}
              >
                {count}
              </button>
            ))}
          </div>
        </Card>

        {/* Category (optional) */}
        {categories.length > 0 && (
          <Card>
            <h2 className="text-lg font-semibold text-neutral-900 mb-4">Category (Optional)</h2>
            <select
              value={selectedCategory}
              onChange={(e) => setSelectedCategory(e.target.value)}
              className="w-full py-2.5 px-3 border border-neutral-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 outline-none"
            >
              <option value="">All Categories</option>
              {categories.map((cat) => (
                <option key={cat} value={cat}>
                  {cat}
                </option>
              ))}
            </select>
          </Card>
        )}

        {/* Start Button */}
        <Button onClick={handleStartInterview} isLoading={loading} className="w-full" size="lg">
          <Play className="w-5 h-5 mr-2" /> Start Interview
        </Button>
      </div>
    </div>
  );
};

export default InterviewSetupPage;
