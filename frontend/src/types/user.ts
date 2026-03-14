// User-related TypeScript types

export interface User {
  id: string;
  email: string;
  first_name: string;
  last_name: string;
  profile_picture?: string;
  job_title?: string;
  target_role?: string;
  experience_level?: string;
  total_interviews: number;
  average_score: number;
  created_at: string;
  is_active: boolean;
}

export interface UserProfile extends User {
  updated_at?: string;
}

export interface AuthResponse {
  success: boolean;
  message: string;
  token: string;
  user: User;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface SignupData {
  email: string;
  first_name: string;
  last_name: string;
  password: string;
}

export interface UserUpdate {
  first_name?: string;
  last_name?: string;
  email?: string;
  profile_picture?: string;
  job_title?: string;
  target_role?: string;
  experience_level?: string;
}
