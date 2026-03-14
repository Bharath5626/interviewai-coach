"""
Answer Evaluator - LLM-based answer quality evaluation using Claude or GPT
"""

from typing import Dict, Any, List, Optional
from utils.logger import logger
from config.settings import settings


async def evaluate_answer(
    question: str,
    transcript: str,
    rubric: Optional[str] = None,
    target_role: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Evaluate an interview answer using LLM (Claude or GPT).
    
    Args:
        question: The interview question text
        transcript: The candidate's transcribed answer
        rubric: Optional evaluation criteria
        target_role: Optional target job role for context
    
    Returns:
        Dict with evaluation metrics and feedback
    """
    if not transcript or len(transcript.strip()) < 10:
        return _get_empty_evaluation("Answer was too short or empty")

    prompt = _build_evaluation_prompt(question, transcript, rubric, target_role)

    try:
        # Try Anthropic Claude first
        if settings.ANTHROPIC_API_KEY:
            return await _evaluate_with_claude(prompt)
        # Fallback to OpenAI GPT
        elif settings.OPENAI_API_KEY:
            return await _evaluate_with_gpt(prompt)
        else:
            logger.warning("No LLM API key configured, using rule-based evaluation")
            return _rule_based_evaluation(question, transcript)
    except Exception as e:
        logger.error(f"LLM evaluation failed: {e}")
        return _rule_based_evaluation(question, transcript)


async def _evaluate_with_claude(prompt: str) -> Dict[str, Any]:
    """Evaluate using Anthropic Claude API."""
    try:
        from anthropic import Anthropic

        client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}],
        )

        return _parse_llm_response(response.content[0].text)
    except Exception as e:
        logger.error(f"Claude evaluation failed: {e}")
        raise


async def _evaluate_with_gpt(prompt: str) -> Dict[str, Any]:
    """Evaluate using OpenAI GPT API."""
    try:
        from openai import OpenAI

        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert interview coach evaluating candidate answers.",
                },
                {"role": "user", "content": prompt},
            ],
            max_tokens=1024,
        )

        return _parse_llm_response(response.choices[0].message.content)
    except Exception as e:
        logger.error(f"GPT evaluation failed: {e}")
        raise


def _build_evaluation_prompt(
    question: str,
    transcript: str,
    rubric: Optional[str],
    target_role: Optional[str],
) -> str:
    """Build the evaluation prompt for the LLM."""
    role_context = f" for a {target_role} position" if target_role else ""
    rubric_context = f"\n\nEvaluation criteria: {rubric}" if rubric else ""

    return f"""Evaluate the following interview answer{role_context}.

Question: {question}

Candidate's Answer: {transcript}
{rubric_context}

Please provide your evaluation in the following format:
RELEVANCE_SCORE: [0-100]
COMPLETENESS_SCORE: [0-100]
STRUCTURE_SCORE: [0-100]
DEPTH_SCORE: [0-100]
KEY_POINTS: [comma-separated list of key points covered]
MISSING_POINTS: [comma-separated list of important missing points]
STRENGTHS: [comma-separated list of strengths]
IMPROVEMENTS: [comma-separated list of areas for improvement]
FEEDBACK: [2-3 sentence constructive feedback paragraph]"""


def _parse_llm_response(response_text: str) -> Dict[str, Any]:
    """Parse LLM response into structured evaluation dict."""
    result = {
        "success": True,
        "relevance_score": 70.0,
        "completeness_score": 65.0,
        "structure_score": 60.0,
        "depth_score": 65.0,
        "key_points_covered": [],
        "missing_points": [],
        "strengths": [],
        "improvements": [],
        "ai_feedback": "",
    }

    lines = response_text.strip().split("\n")
    for line in lines:
        line = line.strip()
        if line.startswith("RELEVANCE_SCORE:"):
            try:
                result["relevance_score"] = float(line.split(":")[1].strip())
            except (ValueError, IndexError):
                pass
        elif line.startswith("COMPLETENESS_SCORE:"):
            try:
                result["completeness_score"] = float(line.split(":")[1].strip())
            except (ValueError, IndexError):
                pass
        elif line.startswith("STRUCTURE_SCORE:"):
            try:
                result["structure_score"] = float(line.split(":")[1].strip())
            except (ValueError, IndexError):
                pass
        elif line.startswith("DEPTH_SCORE:"):
            try:
                result["depth_score"] = float(line.split(":")[1].strip())
            except (ValueError, IndexError):
                pass
        elif line.startswith("KEY_POINTS:"):
            points = line.split(":", 1)[1].strip()
            result["key_points_covered"] = [p.strip() for p in points.split(",") if p.strip()]
        elif line.startswith("MISSING_POINTS:"):
            points = line.split(":", 1)[1].strip()
            result["missing_points"] = [p.strip() for p in points.split(",") if p.strip()]
        elif line.startswith("STRENGTHS:"):
            strengths = line.split(":", 1)[1].strip()
            result["strengths"] = [s.strip() for s in strengths.split(",") if s.strip()]
        elif line.startswith("IMPROVEMENTS:"):
            improvements = line.split(":", 1)[1].strip()
            result["improvements"] = [i.strip() for i in improvements.split(",") if i.strip()]
        elif line.startswith("FEEDBACK:"):
            result["ai_feedback"] = line.split(":", 1)[1].strip()

    return result


def _rule_based_evaluation(question: str, transcript: str) -> Dict[str, Any]:
    """Fallback rule-based evaluation when LLM is not available."""
    words = transcript.split()
    word_count = len(words)

    # Basic heuristics
    relevance_score = min(100, 50 + word_count * 0.5) if word_count > 20 else 30
    completeness_score = min(100, word_count / 2) if word_count > 10 else 20
    structure_score = 60.0 if word_count > 50 else 40.0
    depth_score = min(100, word_count / 3) if word_count > 30 else 30.0

    strengths = []
    improvements = []

    if word_count > 100:
        strengths.append("Detailed response")
    if word_count < 30:
        improvements.append("Provide a more detailed answer")
    if word_count > 50:
        strengths.append("Good level of detail")
    else:
        improvements.append("Add more specific examples")

    return {
        "success": True,
        "relevance_score": round(relevance_score, 1),
        "completeness_score": round(completeness_score, 1),
        "structure_score": round(structure_score, 1),
        "depth_score": round(depth_score, 1),
        "key_points_covered": [],
        "missing_points": [],
        "strengths": strengths,
        "improvements": improvements,
        "ai_feedback": "Please configure an LLM API key for detailed AI-powered feedback.",
    }


def _get_empty_evaluation(reason: str) -> Dict[str, Any]:
    """Return empty evaluation when answer is missing."""
    return {
        "success": False,
        "relevance_score": 0.0,
        "completeness_score": 0.0,
        "structure_score": 0.0,
        "depth_score": 0.0,
        "key_points_covered": [],
        "missing_points": [],
        "strengths": [],
        "improvements": [reason],
        "ai_feedback": reason,
    }
