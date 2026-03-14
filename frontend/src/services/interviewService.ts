// Interview-related API calls

import api from './api';
import { InterviewSession, InterviewSetup, InterviewHistoryItem } from '../types/interview';

export const interviewService = {
  async startInterview(setup: InterviewSetup): Promise<{
    success: boolean;
    session_id: string;
    session: InterviewSession;
  }> {
    const response = await api.post('/interview/start', setup);
    return response.data;
  },

  async uploadAnswer(
    sessionId: string,
    questionIndex: number,
    videoBlob: Blob
  ): Promise<{
    success: boolean;
    message: string;
    current_question_index: number;
    is_complete: boolean;
  }> {
    const formData = new FormData();
    formData.append('question_index', questionIndex.toString());
    formData.append('video', videoBlob, `answer_q${questionIndex}.webm`);

    const response = await api.post(`/interview/upload-answer/${sessionId}`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
      timeout: 60000, // 60s for video upload
    });
    return response.data;
  },

  async getStatus(sessionId: string): Promise<{
    success: boolean;
    session: InterviewSession;
  }> {
    const response = await api.get(`/interview/status/${sessionId}`);
    return response.data;
  },

  async getResults(sessionId: string): Promise<{
    success: boolean;
    session: InterviewSession;
    analysis: unknown;
  }> {
    const response = await api.get(`/interview/results/${sessionId}`);
    return response.data;
  },
};

export default interviewService;
