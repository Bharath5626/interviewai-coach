"""
Analysis Result model - Database schema for AI analysis results
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class SpeechMetrics(BaseModel):
    """Metrics from speech analysis."""
    transcript: str = ""
    word_count: int = 0
    duration_seconds: float = 0.0
    words_per_minute: float = 0.0
    filler_word_count: int = 0
    filler_words_detected: List[str] = []
    clarity_score: float = 0.0  # 0-100
    pace_score: float = 0.0  # 0-100
    confidence_score: float = 0.0  # from tone analysis


class VisualMetrics(BaseModel):
    """Metrics from face/visual analysis."""
    eye_contact_percentage: float = 0.0
    eye_contact_score: float = 0.0  # 0-100
    face_detected_percentage: float = 0.0
    posture_score: float = 0.0  # 0-100
    gestures_detected: int = 0


class EmotionMetrics(BaseModel):
    """Metrics from emotion analysis."""
    dominant_emotion: str = "neutral"
    emotion_distribution: Dict[str, float] = {}
    confidence_level: float = 0.0
    emotion_stability_score: float = 0.0  # 0-100


class ContentMetrics(BaseModel):
    """Metrics from answer content evaluation."""
    relevance_score: float = 0.0  # 0-100
    completeness_score: float = 0.0  # 0-100
    structure_score: float = 0.0  # 0-100 (STAR method, etc.)
    depth_score: float = 0.0  # 0-100
    key_points_covered: List[str] = []
    missing_points: List[str] = []
    strengths: List[str] = []
    improvements: List[str] = []
    ai_feedback: str = ""


class QuestionAnalysis(BaseModel):
    """Complete analysis for a single question."""
    question_id: str
    question_text: str
    speech_metrics: SpeechMetrics = SpeechMetrics()
    visual_metrics: VisualMetrics = VisualMetrics()
    emotion_metrics: EmotionMetrics = EmotionMetrics()
    content_metrics: ContentMetrics = ContentMetrics()
    question_score: float = 0.0  # 0-100
    feedback_summary: str = ""


class AnalysisResultInDB(BaseModel):
    """Analysis result as stored in the database."""
    id: Optional[str] = Field(None, alias="_id")
    session_id: str
    user_id: str
    questions_analysis: List[QuestionAnalysis] = []
    overall_speech_score: float = 0.0
    overall_visual_score: float = 0.0
    overall_emotion_score: float = 0.0
    overall_content_score: float = 0.0
    overall_score: float = 0.0
    grade: str = ""  # A, B, C, D, F
    total_duration: float = 0.0
    strengths: List[str] = []
    improvements: List[str] = []
    recommendations: List[str] = []
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = None

    class Config:
        populate_by_name = True
        json_encoders = {datetime: lambda v: v.isoformat()}


class AnalysisResultResponse(BaseModel):
    """Analysis result returned in API responses."""
    id: str
    session_id: str
    questions_analysis: List[QuestionAnalysis] = []
    overall_speech_score: float = 0.0
    overall_visual_score: float = 0.0
    overall_emotion_score: float = 0.0
    overall_content_score: float = 0.0
    overall_score: float = 0.0
    grade: str = ""
    total_duration: float = 0.0
    strengths: List[str] = []
    improvements: List[str] = []
    recommendations: List[str] = []
    status: str
    created_at: datetime

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}
