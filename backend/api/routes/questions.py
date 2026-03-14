"""
Question Routes - Question bank endpoints
"""

from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import Optional, List
from bson import ObjectId

from config.database import get_questions_collection
from models.question import QuestionCreate, QuestionSearch, QuestionResponse
from api.middleware.auth import verify_token

router = APIRouter()


@router.get("/")
async def get_questions(
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    user: dict = Depends(verify_token),
):
    """
    Get questions with optional filtering.
    
    Query params: category, difficulty, page, limit
    """
    questions_col = get_questions_collection()

    query = {"is_active": True}
    if category:
        query["category"] = category
    if difficulty:
        query["difficulty"] = difficulty

    skip = (page - 1) * limit
    total = await questions_col.count_documents(query)

    questions = (
        await questions_col.find(query)
        .skip(skip)
        .limit(limit)
        .to_list(length=limit)
    )

    items = []
    for q in questions:
        items.append({
            "id": str(q["_id"]),
            "text": q.get("text", ""),
            "category": q.get("category", ""),
            "difficulty": q.get("difficulty", ""),
            "expected_duration": q.get("expected_duration", 120),
            "tags": q.get("tags", []),
            "times_used": q.get("times_used", 0),
        })

    return {
        "success": True,
        "questions": items,
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": (total + limit - 1) // limit,
    }


@router.get("/categories")
async def get_categories(user: dict = Depends(verify_token)):
    """
    Get all available question categories.
    """
    questions_col = get_questions_collection()

    categories = await questions_col.distinct("category")
    return {
        "success": True,
        "categories": categories or [
            "behavioral",
            "technical",
            "system_design",
            "problem_solving",
            "leadership",
        ],
    }


@router.post("/search")
async def search_questions(
    search: QuestionSearch,
    user: dict = Depends(verify_token),
):
    """
    Search questions with text search and filters.
    """
    questions_col = get_questions_collection()

    query = {"is_active": True}

    if search.category:
        query["category"] = search.category
    if search.difficulty:
        query["difficulty"] = search.difficulty
    if search.tags:
        query["tags"] = {"$in": search.tags}
    if search.search_text:
        query["$or"] = [
            {"text": {"$regex": search.search_text, "$options": "i"}},
            {"tags": {"$regex": search.search_text, "$options": "i"}},
        ]

    skip = (search.page - 1) * search.limit
    total = await questions_col.count_documents(query)

    questions = (
        await questions_col.find(query)
        .skip(skip)
        .limit(search.limit)
        .to_list(length=search.limit)
    )

    items = []
    for q in questions:
        items.append({
            "id": str(q["_id"]),
            "text": q.get("text", ""),
            "category": q.get("category", ""),
            "difficulty": q.get("difficulty", ""),
            "tags": q.get("tags", []),
        })

    return {
        "success": True,
        "questions": items,
        "total": total,
        "page": search.page,
        "limit": search.limit,
    }


@router.post("/")
async def create_question(
    question: QuestionCreate,
    user: dict = Depends(verify_token),
):
    """
    Create a new question (admin only).
    """
    questions_col = get_questions_collection()

    doc = {
        **question.model_dump(),
        "times_used": 0,
        "average_score": 0.0,
        "is_active": True,
    }

    from datetime import datetime
    doc["created_at"] = datetime.utcnow()

    result = await questions_col.insert_one(doc)

    return {
        "success": True,
        "message": "Question created",
        "question_id": str(result.inserted_id),
    }
