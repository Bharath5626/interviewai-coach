"""
Scoring module - Combine all analysis metrics into final scores
"""

from typing import Dict, Any, List
from models.analysis_result import (
    SpeechMetrics,
    VisualMetrics,
    EmotionMetrics,
    ContentMetrics,
    QuestionAnalysis,
)
from utils.logger import logger


# Score weights for overall calculation
WEIGHTS = {
    "speech": 0.25,
    "visual": 0.20,
    "emotion": 0.15,
    "content": 0.40,
}


def calculate_question_score(
    speech: Dict[str, Any],
    visual: Dict[str, Any],
    emotion: Dict[str, Any],
    content: Dict[str, Any],
) -> float:
    """
    Calculate the overall score for a single question.
    
    Combines speech, visual, emotion, and content scores with weights.
    """
    speech_score = speech.get("overall_speech_score", 0)
    visual_score = (
        visual.get("eye_contact_score", 0) * 0.6
        + visual.get("posture_score", 0) * 0.4
    )
    emotion_score = emotion.get("emotion_stability_score", 0)
    content_score = (
        content.get("relevance_score", 0) * 0.3
        + content.get("completeness_score", 0) * 0.3
        + content.get("structure_score", 0) * 0.2
        + content.get("depth_score", 0) * 0.2
    )

    overall = (
        speech_score * WEIGHTS["speech"]
        + visual_score * WEIGHTS["visual"]
        + emotion_score * WEIGHTS["emotion"]
        + content_score * WEIGHTS["content"]
    )

    return round(min(100, max(0, overall)), 1)


def calculate_overall_scores(
    questions_analysis: List[QuestionAnalysis],
) -> Dict[str, Any]:
    """
    Calculate overall scores across all questions.
    
    Returns:
        Dict with overall scores, grade, strengths, and improvements
    """
    if not questions_analysis:
        return {
            "overall_speech_score": 0,
            "overall_visual_score": 0,
            "overall_emotion_score": 0,
            "overall_content_score": 0,
            "overall_score": 0,
            "grade": "F",
            "strengths": [],
            "improvements": ["Complete at least one question"],
            "recommendations": [],
        }

    n = len(questions_analysis)

    # Average scores
    speech_scores = [q.speech_metrics.clarity_score for q in questions_analysis]
    visual_scores = [q.visual_metrics.eye_contact_score for q in questions_analysis]
    emotion_scores = [q.emotion_metrics.emotion_stability_score for q in questions_analysis]
    content_scores = [q.content_metrics.relevance_score for q in questions_analysis]
    question_scores = [q.question_score for q in questions_analysis]

    avg_speech = sum(speech_scores) / n if n > 0 else 0
    avg_visual = sum(visual_scores) / n if n > 0 else 0
    avg_emotion = sum(emotion_scores) / n if n > 0 else 0
    avg_content = sum(content_scores) / n if n > 0 else 0
    avg_overall = sum(question_scores) / n if n > 0 else 0

    grade = _get_grade(avg_overall)

    # Aggregate strengths and improvements
    all_strengths = []
    all_improvements = []
    for q in questions_analysis:
        all_strengths.extend(q.content_metrics.strengths)
        all_improvements.extend(q.content_metrics.improvements)

    # Deduplicate
    strengths = list(set(all_strengths))[:5]
    improvements = list(set(all_improvements))[:5]

    # Generate recommendations
    recommendations = _generate_recommendations(
        avg_speech, avg_visual, avg_emotion, avg_content
    )

    return {
        "overall_speech_score": round(avg_speech, 1),
        "overall_visual_score": round(avg_visual, 1),
        "overall_emotion_score": round(avg_emotion, 1),
        "overall_content_score": round(avg_content, 1),
        "overall_score": round(avg_overall, 1),
        "grade": grade,
        "strengths": strengths,
        "improvements": improvements,
        "recommendations": recommendations,
    }


def _get_grade(score: float) -> str:
    """Convert numeric score to letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def _generate_recommendations(
    speech: float, visual: float, emotion: float, content: float
) -> List[str]:
    """Generate personalized recommendations based on scores."""
    recommendations = []

    if speech < 60:
        recommendations.append(
            "Practice speaking clearly and at a steady pace. "
            "Try recording yourself and reviewing for filler words."
        )
    if visual < 60:
        recommendations.append(
            "Work on maintaining eye contact with the camera. "
            "Position your webcam at eye level."
        )
    if emotion < 60:
        recommendations.append(
            "Try to appear more confident and engaged. "
            "Practice in front of a mirror to improve your expressions."
        )
    if content < 60:
        recommendations.append(
            "Structure your answers using the STAR method "
            "(Situation, Task, Action, Result) for behavioral questions."
        )
    if not recommendations:
        recommendations.append(
            "Great job! Keep practicing to maintain your skills."
        )

    return recommendations
