"""
Analysis Controller - Orchestrate AI analysis pipeline
"""

import os
import tempfile
from datetime import datetime
from typing import Dict, Any
from bson import ObjectId

from config.database import (
    get_sessions_collection,
    get_results_collection,
    get_users_collection,
)
from services.ai_analysis.speech_analyzer import analyze_speech
from services.ai_analysis.face_analyzer import analyze_face
from services.ai_analysis.emotion_analyzer import analyze_emotions
from services.ai_analysis.answer_evaluator import evaluate_answer
from services.ai_analysis.scoring import calculate_question_score, calculate_overall_scores
from services.video_processing.extractor import extract_audio, extract_frames
from models.analysis_result import (
    SpeechMetrics,
    VisualMetrics,
    EmotionMetrics,
    ContentMetrics,
    QuestionAnalysis,
    AnalysisResultInDB,
)
from utils.logger import logger
from utils.constants import SESSION_STATUS, ANALYSIS_STATUS


async def orchestrate_analysis(session_id: str) -> Dict[str, Any]:
    """
    Run the full analysis pipeline for an interview session.
    
    Pipeline:
    1. Extract audio from each answer video
    2. Extract frames from each answer video
    3. Analyze speech (transcription, filler words, pace)
    4. Analyze face (eye contact, posture)
    5. Analyze emotions (facial expressions)
    6. Evaluate answer content (LLM)
    7. Calculate scores
    8. Save results
    """
    sessions = get_sessions_collection()
    results_col = get_results_collection()

    session = await sessions.find_one({"_id": ObjectId(session_id)})
    if not session:
        return {"success": False, "message": "Session not found"}

    # Update session status
    await sessions.update_one(
        {"_id": ObjectId(session_id)},
        {"$set": {"status": SESSION_STATUS["ANALYZING"]}},
    )

    logger.info(f"Starting analysis for session {session_id}")

    questions_analysis = []

    for i, qa in enumerate(session.get("questions", [])):
        if not qa.get("video_url"):
            continue

        logger.info(f"Analyzing question {i + 1}/{len(session['questions'])}")

        try:
            video_path = qa["video_url"]
            if video_path.startswith("local://"):
                video_path = video_path.replace("local://", "")

            # Step 1: Extract audio
            audio_result = await extract_audio(video_path)
            audio_path = audio_result.get("audio_path", "")

            # Step 2: Extract frames
            frames_result = await extract_frames(video_path)
            frames_dir = frames_result.get("frames_dir", "")

            # Step 3: Speech analysis
            speech_data = await analyze_speech(audio_path) if audio_path else {}

            # Step 4: Face analysis
            face_data = await analyze_face(frames_dir) if frames_dir else {}

            # Step 5: Emotion analysis
            emotion_data = await analyze_emotions(frames_dir) if frames_dir else {}

            # Step 6: Content evaluation
            content_data = await evaluate_answer(
                question=qa["question_text"],
                transcript=speech_data.get("transcript", ""),
                target_role=session.get("target_role"),
            )

            # Step 7: Build metrics
            speech_metrics = SpeechMetrics(
                transcript=speech_data.get("transcript", ""),
                word_count=speech_data.get("word_count", 0),
                duration_seconds=speech_data.get("duration_seconds", 0),
                words_per_minute=speech_data.get("words_per_minute", 0),
                filler_word_count=speech_data.get("filler_word_count", 0),
                filler_words_detected=speech_data.get("filler_words_detected", []),
                clarity_score=speech_data.get("clarity_score", 0),
                pace_score=speech_data.get("pace_score", 0),
                confidence_score=speech_data.get("confidence_score", 0),
            )

            visual_metrics = VisualMetrics(
                eye_contact_percentage=face_data.get("eye_contact_percentage", 0),
                eye_contact_score=face_data.get("eye_contact_score", 0),
                face_detected_percentage=face_data.get("face_detected_percentage", 0),
                posture_score=face_data.get("posture_score", 0),
            )

            emotion_metrics = EmotionMetrics(
                dominant_emotion=emotion_data.get("dominant_emotion", "neutral"),
                emotion_distribution=emotion_data.get("emotion_distribution", {}),
                confidence_level=emotion_data.get("confidence_level", 0),
                emotion_stability_score=emotion_data.get("emotion_stability_score", 0),
            )

            content_metrics = ContentMetrics(
                relevance_score=content_data.get("relevance_score", 0),
                completeness_score=content_data.get("completeness_score", 0),
                structure_score=content_data.get("structure_score", 0),
                depth_score=content_data.get("depth_score", 0),
                key_points_covered=content_data.get("key_points_covered", []),
                missing_points=content_data.get("missing_points", []),
                strengths=content_data.get("strengths", []),
                improvements=content_data.get("improvements", []),
                ai_feedback=content_data.get("ai_feedback", ""),
            )

            # Calculate question score
            q_score = calculate_question_score(
                speech_data, face_data, emotion_data, content_data
            )

            question_analysis = QuestionAnalysis(
                question_id=qa["question_id"],
                question_text=qa["question_text"],
                speech_metrics=speech_metrics,
                visual_metrics=visual_metrics,
                emotion_metrics=emotion_metrics,
                content_metrics=content_metrics,
                question_score=q_score,
                feedback_summary=content_data.get("ai_feedback", ""),
            )

            questions_analysis.append(question_analysis)

            # Update question analysis status
            await sessions.update_one(
                {"_id": ObjectId(session_id)},
                {"$set": {f"questions.{i}.analysis_status": "completed"}},
            )

        except Exception as e:
            logger.error(f"Analysis failed for question {i}: {e}")
            await sessions.update_one(
                {"_id": ObjectId(session_id)},
                {"$set": {f"questions.{i}.analysis_status": "failed"}},
            )

    # Step 8: Calculate overall scores
    overall = calculate_overall_scores(questions_analysis)

    # Save analysis result
    analysis_doc = {
        "session_id": session_id,
        "user_id": session["user_id"],
        "questions_analysis": [qa.model_dump() for qa in questions_analysis],
        "overall_speech_score": overall["overall_speech_score"],
        "overall_visual_score": overall["overall_visual_score"],
        "overall_emotion_score": overall["overall_emotion_score"],
        "overall_content_score": overall["overall_content_score"],
        "overall_score": overall["overall_score"],
        "grade": overall["grade"],
        "total_duration": sum(
            qa.speech_metrics.duration_seconds for qa in questions_analysis
        ),
        "strengths": overall["strengths"],
        "improvements": overall["improvements"],
        "recommendations": overall["recommendations"],
        "status": ANALYSIS_STATUS["COMPLETED"],
        "created_at": datetime.utcnow(),
        "completed_at": datetime.utcnow(),
    }

    await results_col.insert_one(analysis_doc)

    # Update session status and score
    await sessions.update_one(
        {"_id": ObjectId(session_id)},
        {
            "$set": {
                "status": SESSION_STATUS["ANALYZED"],
                "overall_score": overall["overall_score"],
                "updated_at": datetime.utcnow(),
            }
        },
    )

    # Update user statistics
    users = get_users_collection()
    await users.update_one(
        {"_id": ObjectId(session["user_id"])},
        {
            "$inc": {"total_interviews": 1},
            "$set": {"updated_at": datetime.utcnow()},
        },
    )

    logger.info(
        f"Analysis complete for session {session_id}. "
        f"Score: {overall['overall_score']}, Grade: {overall['grade']}"
    )

    return {
        "success": True,
        "message": "Analysis complete",
        "overall_score": overall["overall_score"],
        "grade": overall["grade"],
    }


async def get_analysis_result(session_id: str) -> Dict[str, Any]:
    """Get analysis result for a session."""
    results_col = get_results_collection()
    result = await results_col.find_one({"session_id": session_id})

    if not result:
        return {"success": False, "message": "Analysis not found"}

    result["id"] = str(result.pop("_id"))
    return {"success": True, "analysis": result}
