// Analysis result TypeScript types

export interface SpeechMetrics {
  transcript: string;
  word_count: number;
  duration_seconds: number;
  words_per_minute: number;
  filler_word_count: number;
  filler_words_detected: string[];
  clarity_score: number;
  pace_score: number;
  confidence_score: number;
}

export interface VisualMetrics {
  eye_contact_percentage: number;
  eye_contact_score: number;
  face_detected_percentage: number;
  posture_score: number;
  gestures_detected: number;
}

export interface EmotionMetrics {
  dominant_emotion: string;
  emotion_distribution: Record<string, number>;
  confidence_level: number;
  emotion_stability_score: number;
}

export interface ContentMetrics {
  relevance_score: number;
  completeness_score: number;
  structure_score: number;
  depth_score: number;
  key_points_covered: string[];
  missing_points: string[];
  strengths: string[];
  improvements: string[];
  ai_feedback: string;
}

export interface QuestionAnalysis {
  question_id: string;
  question_text: string;
  speech_metrics: SpeechMetrics;
  visual_metrics: VisualMetrics;
  emotion_metrics: EmotionMetrics;
  content_metrics: ContentMetrics;
  question_score: number;
  feedback_summary: string;
}

export interface AnalysisResult {
  id: string;
  session_id: string;
  questions_analysis: QuestionAnalysis[];
  overall_speech_score: number;
  overall_visual_score: number;
  overall_emotion_score: number;
  overall_content_score: number;
  overall_score: number;
  grade: string;
  total_duration: number;
  strengths: string[];
  improvements: string[];
  recommendations: string[];
  status: string;
  created_at: string;
}
