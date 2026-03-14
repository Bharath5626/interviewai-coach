"""
Constants module - Backend-wide constants
"""

# Allowed video file formats
ALLOWED_VIDEO_FORMATS = {"mp4", "webm", "avi", "mov", "mkv"}

# Maximum file size in bytes (500MB)
MAX_FILE_SIZE = 500 * 1024 * 1024

# Interview types
INTERVIEW_TYPES = ["behavioral", "technical", "system_design", "mixed"]

# Question categories
QUESTION_CATEGORIES = [
    "behavioral",
    "technical",
    "system_design",
    "problem_solving",
    "leadership",
    "communication",
    "teamwork",
    "adaptability",
]

# Difficulty levels
DIFFICULTY_LEVELS = ["easy", "medium", "hard"]

# Interview session statuses
SESSION_STATUS = {
    "CREATED": "created",
    "IN_PROGRESS": "in_progress",
    "COMPLETED": "completed",
    "ANALYZING": "analyzing",
    "ANALYZED": "analyzed",
    "FAILED": "failed",
}

# Analysis status
ANALYSIS_STATUS = {
    "PENDING": "pending",
    "PROCESSING": "processing",
    "COMPLETED": "completed",
    "FAILED": "failed",
}

# Score ranges
SCORE_RANGES = {
    "excellent": (90, 100),
    "good": (75, 89),
    "average": (60, 74),
    "needs_improvement": (40, 59),
    "poor": (0, 39),
}

# Filler words to detect in speech
FILLER_WORDS = [
    "um", "uh", "like", "you know", "so", "basically",
    "actually", "literally", "right", "I mean", "kind of",
    "sort of", "well", "hmm", "ah", "er",
]

# Default number of questions per interview
DEFAULT_QUESTIONS_COUNT = 5

# Video retention period in days
VIDEO_RETENTION_DAYS = 7

# Rate limiting
RATE_LIMIT_REQUESTS = 100
RATE_LIMIT_WINDOW = 60  # seconds

# JWT token type
TOKEN_TYPE = "bearer"

# Pagination defaults
DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 50
