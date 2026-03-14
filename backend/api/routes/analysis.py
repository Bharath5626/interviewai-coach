"""
Analysis Routes - AI analysis endpoints
"""

from fastapi import APIRouter, HTTPException, status, Depends, BackgroundTasks
from api.controllers.analysis_controller import orchestrate_analysis, get_analysis_result
from api.middleware.auth import verify_token
from utils.logger import logger

router = APIRouter()


@router.post("/trigger/{session_id}")
async def trigger_analysis(
    session_id: str,
    background_tasks: BackgroundTasks,
    user: dict = Depends(verify_token),
):
    """
    Trigger AI analysis for a completed interview session.
    Analysis runs as a background task.
    """
    # Run analysis in background
    background_tasks.add_task(orchestrate_analysis, session_id)

    logger.info(f"Analysis triggered for session {session_id}")

    return {
        "success": True,
        "message": "Analysis started. Check status endpoint for progress.",
        "session_id": session_id,
    }


@router.get("/result/{session_id}")
async def get_result(
    session_id: str,
    user: dict = Depends(verify_token),
):
    """
    Get analysis result for a session.
    """
    result = await get_analysis_result(session_id)
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=result["message"],
        )
    return result


@router.get("/detailed/{session_id}")
async def get_detailed_feedback(
    session_id: str,
    user: dict = Depends(verify_token),
):
    """
    Get detailed feedback for each question in a session.
    """
    result = await get_analysis_result(session_id)
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=result["message"],
        )

    analysis = result["analysis"]
    detailed = []

    for qa in analysis.get("questions_analysis", []):
        detailed.append({
            "question": qa.get("question_text", ""),
            "score": qa.get("question_score", 0),
            "speech": qa.get("speech_metrics", {}),
            "visual": qa.get("visual_metrics", {}),
            "emotion": qa.get("emotion_metrics", {}),
            "content": qa.get("content_metrics", {}),
            "feedback": qa.get("feedback_summary", ""),
        })

    return {
        "success": True,
        "session_id": session_id,
        "overall_score": analysis.get("overall_score", 0),
        "grade": analysis.get("grade", ""),
        "detailed_feedback": detailed,
    }
