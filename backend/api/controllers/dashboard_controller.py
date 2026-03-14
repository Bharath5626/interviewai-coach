"""
Dashboard Controller - Dashboard data processing
"""

from datetime import datetime, timedelta
from typing import Dict, Any, List
from bson import ObjectId

from config.database import (
    get_sessions_collection,
    get_results_collection,
    get_users_collection,
)
from utils.logger import logger


async def calculate_stats(user_id: str) -> Dict[str, Any]:
    """
    Calculate dashboard statistics for a user.
    
    Returns:
        Dict with interview count, average score, improvement data, etc.
    """
    sessions = get_sessions_collection()
    results_col = get_results_collection()

    # Total interviews
    total = await sessions.count_documents({"user_id": user_id})

    # Completed interviews
    completed = await sessions.count_documents(
        {"user_id": user_id, "status": "analyzed"}
    )

    # Average score
    pipeline = [
        {"$match": {"user_id": user_id, "status": "completed"}},
        {"$group": {"_id": None, "avg_score": {"$avg": "$overall_score"}}},
    ]
    agg_result = await results_col.aggregate(pipeline).to_list(length=1)
    avg_score = agg_result[0]["avg_score"] if agg_result else 0

    # Recent scores for trend
    recent_results = (
        await results_col.find({"user_id": user_id})
        .sort("created_at", -1)
        .limit(10)
        .to_list(length=10)
    )

    score_trend = [
        {
            "date": r["created_at"].isoformat(),
            "score": r.get("overall_score", 0),
            "grade": r.get("grade", ""),
        }
        for r in reversed(recent_results)
    ]

    # Category breakdown
    category_pipeline = [
        {"$match": {"user_id": user_id}},
        {
            "$lookup": {
                "from": "interview_sessions",
                "localField": "session_id",
                "foreignField": "_id",
                "as": "session",
            }
        },
    ]

    # Best and worst scores
    best_score = max((r.get("overall_score", 0) for r in recent_results), default=0)
    worst_score = min((r.get("overall_score", 0) for r in recent_results), default=0)

    return {
        "success": True,
        "stats": {
            "total_interviews": total,
            "completed_interviews": completed,
            "average_score": round(avg_score, 1),
            "best_score": round(best_score, 1),
            "worst_score": round(worst_score, 1),
            "score_trend": score_trend,
            "improvement": _calculate_improvement(score_trend),
        },
    }


async def get_user_history(
    user_id: str, page: int = 1, limit: int = 10
) -> Dict[str, Any]:
    """
    Get paginated interview history for a user.
    """
    sessions = get_sessions_collection()

    skip = (page - 1) * limit
    total = await sessions.count_documents({"user_id": user_id})

    history = (
        await sessions.find({"user_id": user_id})
        .sort("created_at", -1)
        .skip(skip)
        .limit(limit)
        .to_list(length=limit)
    )

    items = []
    for session in history:
        items.append({
            "id": str(session["_id"]),
            "interview_type": session.get("interview_type", ""),
            "target_role": session.get("target_role"),
            "difficulty": session.get("difficulty", ""),
            "status": session.get("status", ""),
            "total_questions": session.get("total_questions", 0),
            "overall_score": session.get("overall_score"),
            "created_at": session["created_at"].isoformat(),
            "completed_at": (
                session["completed_at"].isoformat()
                if session.get("completed_at")
                else None
            ),
        })

    return {
        "success": True,
        "history": items,
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": (total + limit - 1) // limit,
    }


async def get_progress(user_id: str) -> Dict[str, Any]:
    """Get user's progress over time with recommendations."""
    results_col = get_results_collection()

    results = (
        await results_col.find({"user_id": user_id})
        .sort("created_at", -1)
        .limit(20)
        .to_list(length=20)
    )

    if not results:
        return {
            "success": True,
            "progress": {
                "speech_trend": [],
                "visual_trend": [],
                "content_trend": [],
                "recommendations": [
                    "Complete your first interview to see progress!"
                ],
            },
        }

    speech_trend = [
        {"date": r["created_at"].isoformat(), "score": r.get("overall_speech_score", 0)}
        for r in reversed(results)
    ]
    visual_trend = [
        {"date": r["created_at"].isoformat(), "score": r.get("overall_visual_score", 0)}
        for r in reversed(results)
    ]
    content_trend = [
        {"date": r["created_at"].isoformat(), "score": r.get("overall_content_score", 0)}
        for r in reversed(results)
    ]

    # Latest recommendations
    latest = results[0]
    recommendations = latest.get("recommendations", [])

    return {
        "success": True,
        "progress": {
            "speech_trend": speech_trend,
            "visual_trend": visual_trend,
            "content_trend": content_trend,
            "recommendations": recommendations,
        },
    }


def _calculate_improvement(score_trend: List[Dict]) -> float:
    """Calculate percentage improvement between first and last scores."""
    if len(score_trend) < 2:
        return 0.0

    first = score_trend[0].get("score", 0)
    last = score_trend[-1].get("score", 0)

    if first == 0:
        return 0.0

    return round(((last - first) / first) * 100, 1)
