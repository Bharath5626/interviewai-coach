// Question TypeScript types

export interface Question {
  id: string;
  text: string;
  category: string;
  difficulty: string;
  expected_duration: number;
  tags: string[];
  rubric?: string;
  follow_up_questions?: string[];
  times_used: number;
  average_score: number;
}

export type QuestionCategory =
  | 'behavioral'
  | 'technical'
  | 'system_design'
  | 'problem_solving'
  | 'leadership'
  | 'communication'
  | 'teamwork'
  | 'adaptability';

export type QuestionDifficulty = 'easy' | 'medium' | 'hard';

export interface QuestionSearch {
  category?: string;
  difficulty?: string;
  tags?: string[];
  search_text?: string;
  page: number;
  limit: number;
}
