"""
============================================
FASTAPI BACKEND - MAIN APPLICATION FILE
============================================
This is the entry point for the FastAPI backend server
It initializes the application, configures middleware, and sets up routes

FILE PURPOSE:
- Create FastAPI application instance
- Configure CORS for frontend communication
- Setup middleware (logging, auth, etc.)
- Register API route handlers
- Configure database connections
- Handle startup and shutdown events

HOW TO RUN:
    Development: uvicorn main:app --reload
    Production: uvicorn main:app --host 0.0.0.0 --port 8000

============================================
"""

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from contextlib import asynccontextmanager
import time
from typing import AsyncGenerator
from fastapi.staticfiles import StaticFiles

# Import configuration
from config.settings import settings

# Import database connection
from config.database import connect_to_mongo, close_mongo_connection

# Import API routers
from api.routes import auth, interview, analysis, dashboard, questions

# Import middleware
from api.middleware.logging import log_request
from api.middleware.auth import verify_token

# Import utilities
from utils.logger import logger


"""
============================================
APPLICATION LIFESPAN EVENTS
============================================
These functions run when the application starts and stops
Use for database connections, loading ML models, etc.
"""

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """
    Application lifespan manager
    Handles startup and shutdown events
    
    STARTUP TASKS:
    - Connect to MongoDB database
    - Load AI/ML models into memory
    - Initialize Redis cache
    - Setup background task queues
    
    SHUTDOWN TASKS:
    - Close database connections
    - Save any pending data
    - Cleanup temporary files
    """
    # ===== STARTUP =====
    logger.info("🚀 Starting InterviewAI Coach Backend...")
    
    # Connect to MongoDB
    logger.info("📦 Connecting to MongoDB...")
    await connect_to_mongo()
    logger.info("✅ MongoDB connected successfully")
    
    # Load AI models (optional - uncomment if using local models)
    # logger.info("🤖 Loading AI models...")
    # await load_whisper_model()
    # await load_emotion_model()
    # logger.info("✅ AI models loaded successfully")
    
    # Initialize Redis (optional)
    # logger.info("💾 Connecting to Redis...")
    # await connect_to_redis()
    # logger.info("✅ Redis connected successfully")
    
    logger.info("✨ Application startup complete!")
    
    # Yield control to the application
    yield
    
    # ===== SHUTDOWN =====
    logger.info("🛑 Shutting down InterviewAI Coach Backend...")
    
    # Close MongoDB connection
    logger.info("📦 Closing MongoDB connection...")
    await close_mongo_connection()
    logger.info("✅ MongoDB connection closed")
    
    # Cleanup Redis (if used)
    # logger.info("💾 Closing Redis connection...")
    # await close_redis_connection()
    
    # Cleanup temporary files
    # logger.info("🗑️  Cleaning up temporary files...")
    # cleanup_temp_videos()
    
    logger.info("👋 Shutdown complete. Goodbye!")
    from fastapi.responses import FileResponse

    @app.get("/favicon.ico", include_in_schema=False)
    async def favicon():
        return FileResponse("static/favicon.ico")

"""
============================================
CREATE FASTAPI APPLICATION
============================================
"""

app = FastAPI(
    
    title="InterviewAI Coach API",
    description="AI-powered mock interview platform with multi-modal analysis",
    version="1.0.0",
    docs_url="/api/docs",  # Swagger UI
    redoc_url="/api/redoc",  # ReDoc
    lifespan=lifespan,  # Attach lifespan manager
)
app.mount("/static", StaticFiles(directory="static"), name="static")

from fastapi.responses import FileResponse

@app.get("/manifest.json", include_in_schema=False)
async def manifest():
    return FileResponse("static/manifest.json")


"""
============================================
CONFIGURE CORS MIDDLEWARE
============================================
Allow frontend (React) to communicate with backend
Essential for development where frontend and backend run on different ports
"""

app.add_middleware(
    CORSMiddleware,
    # Allow requests from these origins
    allow_origins=[
        "http://localhost:3000",      # React development server
        "http://127.0.0.1:3000",
        settings.FRONTEND_URL,         # From environment variables
    ],
    # Allow credentials (cookies, authorization headers)
    allow_credentials=True,
    # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_methods=["*"],
    # Allow all headers
    allow_headers=["*"],
)


"""
============================================
CUSTOM MIDDLEWARE
============================================
"""

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    """
    Middleware to measure and log request processing time
    Adds X-Process-Time header to all responses
    """
    start_time = time.time()
    
    # Process the request
    response = await call_next(request)
    
    # Calculate processing time
    process_time = time.time() - start_time
    
    # Add header to response
    response.headers["X-Process-Time"] = str(round(process_time, 3))
    
    # Log request details
    logger.info(
        f"{request.method} {request.url.path} - "
        f"Status: {response.status_code} - "
        f"Time: {process_time:.3f}s"
    )
    
    return response


"""
============================================
EXCEPTION HANDLERS
============================================
Handle errors gracefully and return consistent JSON responses
"""

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handle validation errors from Pydantic models
    Returns user-friendly error messages
    """
    logger.error(f"Validation error on {request.url.path}: {exc.errors()}")
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "success": False,
            "message": "Validation error",
            "errors": exc.errors(),
        },
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """
    Handle all uncaught exceptions
    Prevents server crashes and logs errors
    """
    logger.error(f"Unhandled exception on {request.url.path}: {str(exc)}", exc_info=True)
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "message": "Internal server error",
            "detail": str(exc) if settings.DEBUG_MODE else "An error occurred",
        },
    )


"""
============================================
ROOT ENDPOINT
============================================
"""

@app.get("/")
async def root():
    """
    Root endpoint - health check and API information
    """
    return {
        "success": True,
        "message": "InterviewAI Coach API is running",
        "version": "1.0.0",
        "docs": "/api/docs",
        "status": "healthy",
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint for monitoring
    Used by load balancers and monitoring services
    """
    return {
        "status": "healthy",
        "timestamp": time.time(),
    }


"""
============================================
REGISTER API ROUTERS
============================================
Each router handles a specific domain of the API
"""

# Authentication routes (/api/auth/*)
app.include_router(
    auth.router,
    prefix="/api/auth",
    tags=["Authentication"],
)

# Interview routes (/api/interview/*)
app.include_router(
    interview.router,
    prefix="/api/interview",
    tags=["Interview"],
)

# Analysis routes (/api/analysis/*) - Internal AI processing
app.include_router(
    analysis.router,
    prefix="/api/analysis",
    tags=["Analysis"],
)

# Dashboard routes (/api/dashboard/*)
app.include_router(
    dashboard.router,
    prefix="/api/dashboard",
    tags=["Dashboard"],
)

# Question bank routes (/api/questions/*)
app.include_router(
    questions.router,
    prefix="/api/questions",
    tags=["Questions"],
)


"""
============================================
DEVELOPMENT UTILITIES
============================================
These endpoints are only available in development mode
"""

if settings.DEBUG_MODE:
    @app.get("/api/debug/routes")
    async def list_routes():
        """
        List all available API routes
        Useful for debugging and documentation
        """
        routes = []
        for route in app.routes:
            if hasattr(route, "methods"):
                routes.append({
                    "path": route.path,
                    "methods": list(route.methods),
                    "name": route.name,
                })
        return {"routes": routes}
    
    
    @app.get("/api/debug/config")
    async def show_config():
        """
        Show current configuration (sanitized)
        """
        return {
            "environment": settings.NODE_ENV,
            "debug_mode": settings.DEBUG_MODE,
            "database": settings.DATABASE_NAME,
            "frontend_url": settings.FRONTEND_URL,
        }


"""
============================================
MAIN EXECUTION
============================================
When running this file directly: python main.py
"""

if __name__ == "__main__":
    import uvicorn
    
    # Run the application
    uvicorn.run(
        "main:app",
        host="0.0.0.0",          # Listen on all network interfaces
        port=8000,                # Port number
        reload=True,              # Auto-reload on code changes (development only)
        log_level="info",         # Logging level
    )


"""
============================================
NOTES FOR DEVELOPERS
============================================

1. RUNNING THE SERVER:
   - Development: uvicorn main:app --reload
   - Production: uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
   
2. API DOCUMENTATION:
   - Swagger UI: http://localhost:8000/api/docs
   - ReDoc: http://localhost:8000/api/redoc
   
3. ADDING NEW ROUTES:
   - Create route file in api/routes/
   - Define endpoints using @router.get, @router.post, etc.
   - Import and include router in this file
   
4. ERROR HANDLING:
   - Use HTTPException for expected errors
   - Validation errors are auto-handled by Pydantic
   - Uncaught exceptions return 500 with sanitized message
   
5. AUTHENTICATION:
   - Protected routes use Depends(verify_token)
   - JWT tokens are validated in middleware
   - User info is available in request.state.user
   
6. DATABASE:
   - MongoDB connection is async (using Motor)
   - Access via: from config.database import db
   - Collections: db.users, db.questions, etc.
   
7. ENVIRONMENT VARIABLES:
   - All config in .env file
   - Accessed via settings object
   - Never commit .env to git
   
8. TESTING:
   - Run tests: pytest
   - Test coverage: pytest --cov
   - Test files in tests/ directory

============================================
"""
