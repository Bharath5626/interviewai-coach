// Navigation bar component

import React, { useState } from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { Menu, X, User, LogOut, BarChart3, History, Settings } from 'lucide-react';
import useAuth from '../hooks/useAuth';
import { ROUTES } from '../utils/constants';

const Navbar: React.FC = () => {
  const { user, isAuthenticated, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  const isActive = (path: string) => location.pathname === path;

  return (
    <nav className="fixed top-0 left-0 right-0 z-50 bg-white border-b border-neutral-200 shadow-sm h-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          {/* Logo */}
          <div className="flex items-center">
            <Link to="/" className="flex items-center space-x-2">
              <BarChart3 className="h-8 w-8 text-primary-600" />
              <span className="text-xl font-bold text-neutral-900">
                InterviewAI <span className="text-primary-600">Coach</span>
              </span>
            </Link>
          </div>

          {/* Desktop navigation */}
          <div className="hidden md:flex items-center space-x-4">
            {isAuthenticated ? (
              <>
                <Link
                  to={ROUTES.DASHBOARD}
                  className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                    isActive(ROUTES.DASHBOARD)
                      ? 'bg-primary-50 text-primary-700'
                      : 'text-neutral-600 hover:text-neutral-900 hover:bg-neutral-50'
                  }`}
                >
                  Dashboard
                </Link>
                <Link
                  to={ROUTES.INTERVIEW_SETUP}
                  className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                    isActive(ROUTES.INTERVIEW_SETUP)
                      ? 'bg-primary-50 text-primary-700'
                      : 'text-neutral-600 hover:text-neutral-900 hover:bg-neutral-50'
                  }`}
                >
                  New Interview
                </Link>
                <Link
                  to={ROUTES.HISTORY}
                  className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                    isActive(ROUTES.HISTORY)
                      ? 'bg-primary-50 text-primary-700'
                      : 'text-neutral-600 hover:text-neutral-900 hover:bg-neutral-50'
                  }`}
                >
                  History
                </Link>

                {/* User menu */}
                <div className="relative ml-4 flex items-center space-x-3">
                  <Link
                    to={ROUTES.PROFILE}
                    className="flex items-center space-x-2 text-neutral-600 hover:text-neutral-900"
                  >
                    <div className="w-8 h-8 rounded-full bg-primary-100 flex items-center justify-center">
                      <User className="h-4 w-4 text-primary-600" />
                    </div>
                    <span className="text-sm font-medium">
                      {user?.first_name}
                    </span>
                  </Link>
                  <button
                    onClick={handleLogout}
                    className="p-2 text-neutral-400 hover:text-neutral-600 rounded-lg hover:bg-neutral-50"
                    title="Logout"
                  >
                    <LogOut className="h-4 w-4" />
                  </button>
                </div>
              </>
            ) : (
              <>
                <Link to={ROUTES.LOGIN} className="btn-secondary text-sm">
                  Log in
                </Link>
                <Link to={ROUTES.SIGNUP} className="btn-primary text-sm">
                  Sign up
                </Link>
              </>
            )}
          </div>

          {/* Mobile menu button */}
          <div className="md:hidden flex items-center">
            <button
              onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
              className="p-2 rounded-lg text-neutral-600 hover:bg-neutral-50"
            >
              {isMobileMenuOpen ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile menu */}
      {isMobileMenuOpen && (
        <div className="md:hidden border-t border-neutral-200 bg-white">
          <div className="px-4 py-3 space-y-2">
            {isAuthenticated ? (
              <>
                <Link to={ROUTES.DASHBOARD} className="block px-3 py-2 rounded-lg text-neutral-700 hover:bg-neutral-50" onClick={() => setIsMobileMenuOpen(false)}>
                  Dashboard
                </Link>
                <Link to={ROUTES.INTERVIEW_SETUP} className="block px-3 py-2 rounded-lg text-neutral-700 hover:bg-neutral-50" onClick={() => setIsMobileMenuOpen(false)}>
                  New Interview
                </Link>
                <Link to={ROUTES.HISTORY} className="block px-3 py-2 rounded-lg text-neutral-700 hover:bg-neutral-50" onClick={() => setIsMobileMenuOpen(false)}>
                  History
                </Link>
                <Link to={ROUTES.PROFILE} className="block px-3 py-2 rounded-lg text-neutral-700 hover:bg-neutral-50" onClick={() => setIsMobileMenuOpen(false)}>
                  Profile
                </Link>
                <button onClick={() => { handleLogout(); setIsMobileMenuOpen(false); }} className="block w-full text-left px-3 py-2 rounded-lg text-error-600 hover:bg-error-50">
                  Logout
                </button>
              </>
            ) : (
              <>
                <Link to={ROUTES.LOGIN} className="block px-3 py-2 rounded-lg text-neutral-700 hover:bg-neutral-50" onClick={() => setIsMobileMenuOpen(false)}>
                  Log in
                </Link>
                <Link to={ROUTES.SIGNUP} className="block px-3 py-2 rounded-lg text-primary-600 font-medium hover:bg-primary-50" onClick={() => setIsMobileMenuOpen(false)}>
                  Sign up
                </Link>
              </>
            )}
          </div>
        </div>
      )}
    </nav>
  );
};

export default Navbar;
