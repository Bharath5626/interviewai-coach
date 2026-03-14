// App-wide constants

export const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

export const ROUTES = {
  HOME: '/',
  LOGIN: '/login',
  SIGNUP: '/signup',
  DASHBOARD: '/dashboard',
  INTERVIEW_SETUP: '/interview/setup',
  INTERVIEW_SESSION: '/interview/session',
  RESULTS: '/results',
  HISTORY: '/history',
  PROFILE: '/profile',
} as const;

export const INTERVIEW_TYPES = [
  { value: 'behavioral', label: 'Behavioral' },
  { value: 'technical', label: 'Technical' },
  { value: 'system_design', label: 'System Design' },
  { value: 'mixed', label: 'Mixed' },
] as const;

export const DIFFICULTY_LEVELS = [
  { value: 'easy', label: 'Easy' },
  { value: 'medium', label: 'Medium' },
  { value: 'hard', label: 'Hard' },
] as const;

export const SCORE_COLORS = {
  excellent: '#22c55e',
  good: '#3b82f6',
  average: '#f59e0b',
  needs_improvement: '#ef4444',
  poor: '#dc2626',
} as const;

export const MESSAGES = {
  LOGIN_SUCCESS: 'Successfully logged in!',
  SIGNUP_SUCCESS: 'Account created successfully!',
  LOGOUT_SUCCESS: 'Logged out successfully',
  SESSION_EXPIRED: 'Your session has expired. Please log in again.',
  UPLOAD_SUCCESS: 'Answer uploaded successfully',
  ANALYSIS_STARTED: 'Analysis has been started. This may take a few minutes.',
  GENERIC_ERROR: 'Something went wrong. Please try again.',
} as const;
