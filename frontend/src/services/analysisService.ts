// Analysis results API calls

import api from './api';
import { AnalysisResult } from '../types/analysis';

export const analysisService = {
  async triggerAnalysis(sessionId: string): Promise<{
    success: boolean;
    message: string;
  }> {
    const response = await api.post(`/analysis/trigger/${sessionId}`);
    return response.data;
  },

  async getAnalysis(sessionId: string): Promise<{
    success: boolean;
    analysis: AnalysisResult;
  }> {
    const response = await api.get(`/analysis/result/${sessionId}`);
    return response.data;
  },

  async getDetailedFeedback(sessionId: string): Promise<{
    success: boolean;
    session_id: string;
    overall_score: number;
    grade: string;
    detailed_feedback: Array<{
      question: string;
      score: number;
      speech: Record<string, unknown>;
      visual: Record<string, unknown>;
      emotion: Record<string, unknown>;
      content: Record<string, unknown>;
      feedback: string;
    }>;
  }> {
    const response = await api.get(`/analysis/detailed/${sessionId}`);
    return response.data;
  },
};

export default analysisService;
