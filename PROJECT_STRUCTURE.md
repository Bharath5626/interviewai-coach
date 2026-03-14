# COMPLETE PROJECT STRUCTURE - InterviewAI Coach

This document describes EVERY file and folder in the project with detailed descriptions.

## Directory Tree

```
interviewai-coach/
├── README.md                              # Main project documentation
├── .env.example                           # Environment variables template
├── .gitignore                             # Git ignore rules
├── docker-compose.yml                     # Docker configuration (optional)
│
├── frontend/                              # React TypeScript Frontend
│   ├── public/
│   │   ├── index.html                     # Main HTML template
│   │   ├── favicon.ico                    # Browser tab icon
│   │   ├── manifest.json                  # PWA manifest
│   │   └── robots.txt                     # SEO robots file
│   │
│   ├── src/
│   │   ├── components/                    # Reusable React components
│   │   │   ├── Navbar.tsx                 # Navigation bar component
│   │   │   ├── Footer.tsx                 # Footer component
│   │   │   ├── Button.tsx                 # Reusable button component
│   │   │   ├── Card.tsx                   # Card container component
│   │   │   ├── Loading.tsx                # Loading spinner component
│   │   │   ├── PrivateRoute.tsx           # Protected route wrapper
│   │   │   ├── VideoRecorder.tsx          # Webcam recording component
│   │   │   ├── QuestionDisplay.tsx        # Shows interview questions
│   │   │   ├── Timer.tsx                  # Countdown timer component
│   │   │   ├── ScoreCard.tsx              # Displays scores/metrics
│   │   │   ├── ProgressBar.tsx            # Progress indicator
│   │   │   ├── Chart.tsx                  # Wrapper for Chart.js
│   │   │   └── Modal.tsx                  # Modal dialog component
│   │   │
│   │   ├── pages/                         # Page-level components (routes)
│   │   │   ├── LandingPage.tsx            # Home/marketing page
│   │   │   ├── LoginPage.tsx              # User login page
│   │   │   ├── SignupPage.tsx             # User registration page
│   │   │   ├── DashboardPage.tsx          # Main dashboard after login
│   │   │   ├── InterviewSetupPage.tsx     # Configure interview parameters
│   │   │   ├── InterviewSessionPage.tsx   # Live interview recording page
│   │   │   ├── ResultsPage.tsx            # View analysis results
│   │   │   ├── HistoryPage.tsx            # Past interview attempts
│   │   │   ├── ProfilePage.tsx            # User profile and settings
│   │   │   └── NotFoundPage.tsx           # 404 error page
│   │   │
│   │   ├── services/                      # API communication layer
│   │   │   ├── api.ts                     # Axios instance configuration
│   │   │   ├── authService.ts             # Authentication API calls
│   │   │   ├── interviewService.ts        # Interview-related API calls
│   │   │   ├── analysisService.ts         # Analysis results API calls
│   │   │   ├── dashboardService.ts        # Dashboard data API calls
│   │   │   └── questionService.ts         # Question bank API calls
│   │   │
│   │   ├── utils/                         # Utility functions
│   │   │   ├── formatDate.ts              # Date formatting helpers
│   │   │   ├── validation.ts              # Form validation functions
│   │   │   ├── storage.ts                 # localStorage helpers
│   │   │   ├── constants.ts               # App-wide constants
│   │   │   └── helpers.ts                 # Misc helper functions
│   │   │
│   │   ├── hooks/                         # Custom React hooks
│   │   │   ├── useAuth.ts                 # Authentication hook
│   │   │   ├── useMediaRecorder.ts        # Video recording hook
│   │   │   ├── useTimer.ts                # Timer/countdown hook
│   │   │   ├── useDebounce.ts             # Debounce hook
│   │   │   └── useLocalStorage.ts         # localStorage hook
│   │   │
│   │   ├── context/                       # React Context providers
│   │   │   ├── AuthContext.tsx            # Authentication state management
│   │   │   ├── InterviewContext.tsx       # Interview session state
│   │   │   └── ThemeContext.tsx           # Theme/dark mode context
│   │   │
│   │   ├── types/                         # TypeScript type definitions
│   │   │   ├── user.ts                    # User-related types
│   │   │   ├── interview.ts               # Interview-related types
│   │   │   ├── question.ts                # Question types
│   │   │   ├── analysis.ts                # Analysis result types
│   │   │   └── api.ts                     # API response types
│   │   │
│   │   ├── App.tsx                        # Main App component with routing
│   │   ├── index.tsx                      # Application entry point
│   │   └── index.css                      # Global CSS styles
│   │
│   ├── package.json                       # Frontend dependencies
│   ├── tsconfig.json                      # TypeScript configuration
│   ├── tailwind.config.js                 # Tailwind CSS configuration
│   └── postcss.config.js                  # PostCSS configuration
│
├── backend/                               # Python FastAPI Backend
│   ├── api/
│   │   ├── routes/                        # API route definitions
│   │   │   ├── __init__.py                # Routes package init
│   │   │   ├── auth.py                    # Auth endpoints (login, signup, logout)
│   │   │   ├── interview.py               # Interview endpoints (start, upload, status)
│   │   │   ├── analysis.py                # AI analysis endpoints (internal)
│   │   │   ├── dashboard.py               # Dashboard data endpoints
│   │   │   └── questions.py               # Question bank endpoints
│   │   │
│   │   ├── controllers/                   # Request handlers (business logic)
│   │   │   ├── __init__.py                # Controllers package init
│   │   │   ├── auth_controller.py         # Auth business logic
│   │   │   ├── interview_controller.py    # Interview session logic
│   │   │   ├── analysis_controller.py     # Analysis orchestration
│   │   │   └── dashboard_controller.py    # Dashboard data processing
│   │   │
│   │   └── middleware/                    # Custom middleware
│   │       ├── __init__.py                # Middleware package init
│   │       ├── auth.py                    # JWT verification middleware
│   │       ├── logging.py                 # Request logging middleware
│   │       └── rate_limit.py              # Rate limiting middleware
│   │
│   ├── models/                            # Database models (schemas)
│   │   ├── __init__.py                    # Models package init
│   │   ├── user.py                        # User model
│   │   ├── question.py                    # Question model
│   │   ├── interview_session.py           # Interview session model
│   │   └── analysis_result.py             # Analysis result model
│   │
│   ├── services/                          # Business logic services
│   │   ├── ai_analysis/                   # AI/ML analysis modules
│   │   │   ├── __init__.py                # AI analysis package init
│   │   │   ├── speech_analyzer.py         # Speech-to-text + analysis
│   │   │   ├── face_analyzer.py           # Face detection + eye tracking
│   │   │   ├── emotion_analyzer.py        # Emotion recognition
│   │   │   ├── answer_evaluator.py        # LLM-based answer evaluation
│   │   │   └── scoring.py                 # Overall score calculation
│   │   │
│   │   ├── video_processing/              # Video handling utilities
│   │   │   ├── __init__.py                # Video processing package init
│   │   │   ├── extractor.py               # Extract audio/frames from video
│   │   │   ├── storage.py                 # Upload/download from S3
│   │   │   └── cleanup.py                 # Delete old videos
│   │   │
│   │   ├── __init__.py                    # Services package init
│   │   ├── auth_service.py                # Authentication service
│   │   └── email_service.py               # Email notifications (optional)
│   │
│   ├── utils/                             # Helper utilities
│   │   ├── __init__.py                    # Utils package init
│   │   ├── logger.py                      # Logging configuration
│   │   ├── security.py                    # Password hashing, JWT tokens
│   │   ├── validators.py                  # Input validation functions
│   │   └── constants.py                   # Backend constants
│   │
│   ├── config/                            # Configuration files
│   │   ├── __init__.py                    # Config package init
│   │   ├── settings.py                    # Environment variables loader
│   │   └── database.py                    # MongoDB connection setup
│   │
│   ├── main.py                            # FastAPI app entry point
│   └── requirements.txt                   # Python dependencies
│
├── docs/                                  # Project documentation
│   ├── API_DOCUMENTATION.md               # Complete API reference
│   ├── SETUP_GUIDE.md                     # Installation instructions
│   ├── ARCHITECTURE.md                    # System architecture details
│   ├── DATABASE_SCHEMA.md                 # Database design documentation
│   └── DEPLOYMENT.md                      # Deployment guide
│
└── scripts/                               # Utility scripts
    ├── setup_dev.sh                       # Setup development environment
    ├── seed_questions.py                  # Populate question bank
    ├── cleanup_old_videos.py              # Delete expired videos
    └── migrate_database.py                # Database migration script
```

## File Descriptions by Category

### Configuration Files (Root Level)

**README.md**
- Main project documentation
- Overview, features, installation instructions
- Links to other documentation

**.env.example**
- Template for environment variables
- Copy to .env and fill in actual values
- Contains API keys, database URLs, etc.
- NEVER commit .env to git

**.gitignore**
- Specifies files/folders to exclude from Git
- Prevents committing secrets, dependencies, build files
- Includes node_modules/, venv/, .env, etc.

**docker-compose.yml**
- Docker container configuration (optional)
- Defines services: frontend, backend, MongoDB, Redis
- Useful for consistent development environments

---

### Frontend Files

**Frontend - Build Configuration**

- **package.json**: NPM dependencies and scripts
- **tsconfig.json**: TypeScript compiler options
- **tailwind.config.js**: Tailwind CSS theme customization
- **postcss.config.js**: PostCSS plugins configuration

**Frontend - Public Directory**

- **index.html**: Base HTML template, React mounts here
- **favicon.ico**: Browser tab icon
- **manifest.json**: PWA configuration for mobile install
- **robots.txt**: SEO instructions for search engines

**Frontend - Components (src/components/)**

All reusable UI components:

- **Navbar.tsx**: Top navigation bar, shows logo, links, user menu
- **Footer.tsx**: Bottom footer with links and copyright
- **Button.tsx**: Styled button with variants (primary, secondary, etc.)
- **Card.tsx**: Container component with shadow and padding
- **Loading.tsx**: Spinner/skeleton for loading states
- **PrivateRoute.tsx**: Wrapper that redirects to login if not authenticated
- **VideoRecorder.tsx**: Webcam access and video recording logic
- **QuestionDisplay.tsx**: Shows current interview question with formatting
- **Timer.tsx**: Countdown timer for timed questions
- **ScoreCard.tsx**: Displays score with color-coded badges
- **ProgressBar.tsx**: Shows completion percentage
- **Chart.tsx**: Wrapper for Chart.js graphs
- **Modal.tsx**: Popup dialog for confirmations, alerts

**Frontend - Pages (src/pages/)**

Full page components mapped to routes:

- **LandingPage.tsx**: Marketing page, features, pricing, call-to-action
- **LoginPage.tsx**: Email/password login form
- **SignupPage.tsx**: Registration form with validation
- **DashboardPage.tsx**: Overview of stats, recent interviews, quick start
- **InterviewSetupPage.tsx**: Select type, role, difficulty
- **InterviewSessionPage.tsx**: Live interview with video recording
- **ResultsPage.tsx**: Detailed analysis report with charts
- **HistoryPage.tsx**: List of all past interviews with scores
- **ProfilePage.tsx**: Edit profile, change password, subscription
- **NotFoundPage.tsx**: 404 error page

**Frontend - Services (src/services/)**

API communication layer:

- **api.ts**: Axios instance with interceptors, base URL, auth headers
- **authService.ts**: login(), signup(), logout(), refreshToken()
- **interviewService.ts**: startInterview(), uploadAnswer(), getResults()
- **analysisService.ts**: getAnalysis(), getDetailedFeedback()
- **dashboardService.ts**: getStats(), getProgress(), getRecommendations()
- **questionService.ts**: getQuestions(), searchQuestions()

**Frontend - Utils (src/utils/)**

Helper functions:

- **formatDate.ts**: formatDate(), timeAgo(), dateDifference()
- **validation.ts**: validateEmail(), validatePassword(), validateRequired()
- **storage.ts**: saveToLocal(), getFromLocal(), removeFromLocal()
- **constants.ts**: API_URL, ROUTES, COLORS, MESSAGES
- **helpers.ts**: capitalizeFirstLetter(), truncateText(), etc.

**Frontend - Hooks (src/hooks/)**

Custom React hooks for reusable logic:

- **useAuth.ts**: Access auth context, login, logout, user data
- **useMediaRecorder.ts**: Start/stop recording, get video blob
- **useTimer.ts**: Countdown timer logic
- **useDebounce.ts**: Debounce values (for search input)
- **useLocalStorage.ts**: Sync state with localStorage

**Frontend - Context (src/context/)**

Global state management:

- **AuthContext.tsx**: User authentication state, login status, user info
- **InterviewContext.tsx**: Current interview session data
- **ThemeContext.tsx**: Dark/light mode toggle

**Frontend - Types (src/types/)**

TypeScript type definitions:

- **user.ts**: User, UserProfile, AuthResponse
- **interview.ts**: Interview, InterviewSession, QuestionAnswer
- **question.ts**: Question, QuestionCategory, Difficulty
- **analysis.ts**: AnalysisResult, SpeechMetrics, VisualMetrics
- **api.ts**: APIResponse, APIError, PaginatedResponse

---

### Backend Files

**Backend - API Routes (api/routes/)**

Define API endpoints:

- **auth.py**: POST /login, POST /signup, POST /logout, GET /me
- **interview.py**: POST /start, POST /upload-answer, GET /status, GET /results
- **analysis.py**: Internal endpoints for AI processing
- **dashboard.py**: GET /stats, GET /history, GET /progress
- **questions.py**: GET /questions, GET /categories, POST /search

**Backend - Controllers (api/controllers/)**

Business logic for routes:

- **auth_controller.py**: validate_credentials(), create_user(), generate_token()
- **interview_controller.py**: create_session(), process_answer(), get_results()
- **analysis_controller.py**: orchestrate_analysis(), combine_results()
- **dashboard_controller.py**: calculate_stats(), get_user_history()

**Backend - Middleware (api/middleware/)**

Request processing:

- **auth.py**: verify_jwt_token(), get_current_user()
- **logging.py**: log_request_details(), log_response()
- **rate_limit.py**: check_rate_limit(), increment_counter()

**Backend - Models (models/)**

Database schemas:

- **user.py**: User model with email, password_hash, created_at, etc.
- **question.py**: Question model with text, category, difficulty, rubric
- **interview_session.py**: InterviewSession with user_id, questions, status
- **analysis_result.py**: AnalysisResult with all metrics and scores

**Backend - AI Analysis Services (services/ai_analysis/)**

Core AI processing modules:

- **speech_analyzer.py**: Whisper integration, filler word detection, pace calculation
- **face_analyzer.py**: MediaPipe integration, eye contact tracking
- **emotion_analyzer.py**: DeepFace integration, emotion recognition
- **answer_evaluator.py**: Claude/GPT integration, answer quality scoring
- **scoring.py**: Combine all metrics into final scores

**Backend - Video Processing (services/video_processing/)**

Video handling:

- **extractor.py**: Extract audio with FFmpeg, extract frames
- **storage.py**: Upload to S3, generate signed URLs, download
- **cleanup.py**: Delete videos older than 7 days

**Backend - Utils (utils/)**

Helper functions:

- **logger.py**: Setup logging, log formatters
- **security.py**: hash_password(), verify_password(), create_token()
- **validators.py**: validate_email(), validate_video_file()
- **constants.py**: ALLOWED_VIDEO_FORMATS, MAX_FILE_SIZE, etc.

**Backend - Config (config/)**

Configuration management:

- **settings.py**: Load environment variables with pydantic
- **database.py**: MongoDB connection, get_database(), collections

---

### Documentation Files (docs/)

**API_DOCUMENTATION.md**
- Complete API reference
- Every endpoint with request/response examples
- Authentication requirements
- Error codes

**SETUP_GUIDE.md**
- Step-by-step installation
- Prerequisites
- Environment setup
- Running development servers

**ARCHITECTURE.md**
- System design diagrams
- Data flow explanations
- Technology choices rationale
- Scalability considerations

**DATABASE_SCHEMA.md**
- Collection structures
- Field descriptions
- Indexes
- Relationships

**DEPLOYMENT.md**
- Production deployment steps
- Environment configuration
- Monitoring setup
- Backup procedures

---

### Scripts (scripts/)

**setup_dev.sh**
- Bash script to setup development environment
- Installs dependencies, creates .env, sets up database

**seed_questions.py**
- Populates database with initial question bank
- 500+ curated questions

**cleanup_old_videos.py**
- Cron job to delete videos older than 7 days
- Runs daily

**migrate_database.py**
- Database migration script for schema changes

---

## Key Concepts

### Frontend Architecture
- Component-based with React
- TypeScript for type safety
- Tailwind CSS for styling
- Context API for global state
- Axios for API calls
- React Router for navigation

### Backend Architecture
- RESTful API with FastAPI
- Async/await for performance
- MongoDB for data persistence
- JWT for authentication
- Celery for background tasks
- S3 for video storage

### AI Pipeline
1. Video uploaded to backend
2. Extract audio → Whisper API → Transcript
3. Extract frames → MediaPipe → Face landmarks
4. Frames → DeepFace → Emotions
5. Transcript + Question → LLM → Evaluation
6. Combine all → Final score
7. Store in database
8. Return to frontend

### Data Flow
1. User records answer in browser
2. Video uploaded to backend
3. Saved to S3
4. Analysis triggered (Celery task)
5. AI models process video
6. Results saved to MongoDB
7. Frontend polls /status endpoint
8. Results displayed when ready

---

This structure provides a clear separation of concerns, making the codebase maintainable and scalable.
