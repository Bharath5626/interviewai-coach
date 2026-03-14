// Dashboard data API calls

import api from './api';

export interface DashboardStats {
  total_interviews: number;
  completed_interviews: number;
  average_score: number;
  best_score: number;
  worst_score: number;
  score_trend: Array<{ date: string; score: number; grade: string }>;
  improvement: number;
}

export interface ProgressData {
  speech_trend: Array<{ date: string; score: number }>;
  visual_trend: Array<{ date: string; score: number }>;
  content_trend: Array<{ date: string; score: number }>;
  recommendations: string[];
}

export const dashboardService = {
  async getStats(): Promise<{ success: boolean; stats: DashboardStats }> {
    const response = await api.get('/dashboard/stats');
    return response.data;
  },

  async getHistory(page: number = 1, limit: number = 10): Promise<{
    success: boolean;
    history: Array<{
      id: string;
      interview_type: string;
      target_role?: string;
      difficulty: string;
      status: string;
      total_questions: number;
      overall_score?: number;
      created_at: string;
      completed_at?: string;
    }>;
    total: number;
    page: number;
    limit: number;
    total_pages: number;
  }> {
    const response = await api.get(`/dashboard/history?page=${page}&limit=${limit}`);
    return response.data;
  },

  async getProgress(): Promise<{ success: boolean; progress: ProgressData }> {
    const response = await api.get('/dashboard/progress');
    return response.data;
  },
};

export default dashboardService;
