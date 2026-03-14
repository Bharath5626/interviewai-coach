// Question bank API calls

import api from './api';
import { Question, QuestionSearch } from '../types/question';

export const questionService = {
  async getQuestions(
    category?: string,
    difficulty?: string,
    page: number = 1,
    limit: number = 10
  ): Promise<{
    success: boolean;
    questions: Question[];
    total: number;
    page: number;
    total_pages: number;
  }> {
    const params = new URLSearchParams();
    if (category) params.append('category', category);
    if (difficulty) params.append('difficulty', difficulty);
    params.append('page', page.toString());
    params.append('limit', limit.toString());

    const response = await api.get(`/questions?${params.toString()}`);
    return response.data;
  },

  async getCategories(): Promise<{ success: boolean; categories: string[] }> {
    const response = await api.get('/questions/categories');
    return response.data;
  },

  async searchQuestions(search: QuestionSearch): Promise<{
    success: boolean;
    questions: Question[];
    total: number;
  }> {
    const response = await api.post('/questions/search', search);
    return response.data;
  },
};

export default questionService;
