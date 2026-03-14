// Authentication API calls

import api from './api';
import { AuthResponse, LoginCredentials, SignupData, User, UserUpdate } from '../types/user';

export const authService = {
  async login(credentials: LoginCredentials): Promise<AuthResponse> {
    const response = await api.post('/auth/login', credentials);
    return response.data;
  },

  async signup(data: SignupData): Promise<AuthResponse> {
    const response = await api.post('/auth/signup', data);
    return response.data;
  },

  async logout(): Promise<void> {
    try {
      await api.post('/auth/logout');
    } finally {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
    }
  },

  async getProfile(): Promise<{ success: boolean; user: User }> {
    const response = await api.get('/auth/me');
    return response.data;
  },

  async updateProfile(data: UserUpdate): Promise<{ success: boolean; user: User }> {
    const response = await api.put('/auth/profile', data);
    return response.data;
  },

  // Helper: save auth data to localStorage
  saveAuthData(token: string, user: User): void {
    localStorage.setItem('token', token);
    localStorage.setItem('user', JSON.stringify(user));
  },

  // Helper: get stored user
  getStoredUser(): User | null {
    const userData = localStorage.getItem('user');
    return userData ? JSON.parse(userData) : null;
  },

  // Helper: get stored token
  getToken(): string | null {
    return localStorage.getItem('token');
  },

  // Helper: check if user is authenticated
  isAuthenticated(): boolean {
    return !!localStorage.getItem('token');
  },
};

export default authService;
