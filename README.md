# InterviewAI Coach - AI-Powered Mock Interview Platform

## Project Overview
An intelligent web application that conducts realistic mock interviews using AI and provides comprehensive feedback on speech, body language, eye contact, emotions, and answer quality.

## Project Structure

```
interviewai-coach/
├── frontend/                 # React frontend application
│   ├── public/              # Static files (index.html, favicon, etc.)
│   ├── src/
│   │   ├── components/      # Reusable React components
│   │   ├── pages/           # Page-level components (routes)
│   │   ├── services/        # API communication services
│   │   ├── utils/           # Utility functions
│   │   ├── hooks/           # Custom React hooks
│   │   ├── context/         # React Context for state management
│   │   ├── types/           # TypeScript type definitions
│   │   ├── App.tsx          # Main App component
│   │   └── index.tsx        # Application entry point
│   ├── package.json         # Frontend dependencies
│   └── tsconfig.json        # TypeScript configuration
│
├── backend/                 # Python FastAPI backend
│   ├── api/
│   │   ├── routes/          # API route definitions
│   │   ├── controllers/     # Request handlers
│   │   └── middleware/      # Authentication, logging, etc.
│   ├── models/              # Database models (MongoDB schemas)
│   ├── services/
│   │   ├── ai_analysis/     # AI/ML analysis modules
│   │   └── video_processing/# Video handling utilities
│   ├── utils/               # Helper functions
│   ├── config/              # Configuration files
│   ├── main.py              # FastAPI application entry point
│   └── requirements.txt     # Python dependencies
│
├── docs/                    # Project documentation
│   ├── API_DOCUMENTATION.md
│   ├── SETUP_GUIDE.md
│   └── ARCHITECTURE.md
│
├── scripts/                 # Utility scripts
│   ├── setup_dev.sh         # Development environment setup
│   └── seed_questions.py    # Seed question bank
│
├── .env.example             # Environment variables template
├── .gitignore               # Git ignore rules
├── docker-compose.yml       # Docker setup (optional)
└── README.md                # This file
```

## Tech Stack

### Frontend
- React 18+ with TypeScript
- Tailwind CSS for styling
- WebRTC for video recording
- Axios for API calls
- React Router for navigation
- Chart.js for data visualization

### Backend
- Python 3.10+ with FastAPI
- MongoDB for database
- Redis for caching
- AWS S3 for video storage
- Celery for async task processing

### AI/ML
- OpenAI Whisper (speech-to-text)
- Google MediaPipe (face detection)
- DeepFace (emotion recognition)
- Claude API or GPT-4 (answer evaluation)

## Getting Started

### Prerequisites
- Node.js 18+
- Python 3.10+
- MongoDB (local or Atlas)
- Redis (optional for development)

### Installation

1. Clone the repository
2. Setup frontend:
   ```bash
   cd frontend
   npm install
   ```

3. Setup backend:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. Configure environment variables (copy .env.example to .env)

5. Run development servers:
   ```bash
   # Frontend (in frontend/ directory)
   npm start
   
   # Backend (in backend/ directory)
   uvicorn main:app --reload
   ```

## Development Timeline
- **Weeks 1-2:** Project setup, basic UI, video recording
- **Weeks 3-4:** Backend API, database, authentication
- **Weeks 5-6:** Speech analysis integration
- **Weeks 7-8:** Visual analysis (face, emotions, eye tracking)
- **Weeks 9-10:** Answer evaluation, scoring system
- **Weeks 11-12:** Reports, dashboard, deployment

## Features
- ✅ AI-powered question asking
- ✅ Video recording with webcam
- ✅ Speech analysis (transcription, filler words, pace)
- ✅ Visual analysis (eye contact, emotions, body language)
- ✅ Answer quality evaluation via LLM
- ✅ Detailed performance reports
- ✅ Progress tracking over time
- ✅ Company-specific interview modes

## License
MIT License - Educational Project

## Contributors
[Your Name] - B.Tech Information Technology Final Year Project

## Contact
[Your Email]
