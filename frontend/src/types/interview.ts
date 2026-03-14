// Interview-related TypeScript types

export interface QuestionAnswer {
  question_id: string;
  question_text: string;
  video_url?: string;
  audio_url?: string;
  transcript?: string;
  duration: number;
  answered_at?: string;
  analysis_status: string;
}

export interface InterviewSession {
  id: string;
  user_id: string;
  interview_type: string;
  target_role?: string;
  difficulty: string;
  status: string;
  questions: QuestionAnswer[];
  current_question_index: number;
  total_questions: number;
  overall_score?: number;
  started_at?: string;
  completed_at?: string;
  created_at: string;
}

export interface InterviewSetup {
  interview_type: string;
  target_role?: string;
  difficulty: string;
  num_questions: number;
}

export interface InterviewHistoryItem {
  id: string;
  interview_type: string;
  target_role?: string;
  difficulty: string;
  status: string;
  total_questions: number;
  overall_score?: number;
  created_at: string;
  completed_at?: string;
}

export type InterviewType = 'behavioral' | 'technical' | 'system_design' | 'mixed';
export type Difficulty = 'easy' | 'medium' | 'hard';
export type SessionStatus = 'created' | 'in_progress' | 'completed' | 'analyzing' | 'analyzed' | 'failed';
