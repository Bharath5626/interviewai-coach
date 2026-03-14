/**
 * ============================================
 * MAIN APP COMPONENT
 * ============================================
 * This is the root component of the application
 * It sets up routing, global providers, and layout structure
 * 
 * FILE PURPOSE:
 * - Configure React Router for navigation
 * - Provide global context (auth, theme, etc.)
 * - Define application layout structure
 * - Setup toast notifications
 * 
 * COMPONENT TREE:
 * App
 *  ├── AuthProvider (manages user authentication state)
 *  ├── Router (handles navigation)
 *  │   ├── PublicRoutes (login, signup)
 *  │   └── PrivateRoutes (dashboard, interview, etc.)
 *  └── Toast (notifications)
 * ============================================
 */

import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';

/**
 * IMPORT PAGES
 * Each page represents a different route/screen in the application
 */
// Public pages (accessible without login)
import LandingPage from './pages/LandingPage';
import LoginPage from './pages/LoginPage';
import SignupPage from './pages/SignupPage';

// Private pages (require authentication)
import DashboardPage from './pages/DashboardPage';
import InterviewSetupPage from './pages/InterviewSetupPage';
import InterviewSessionPage from './pages/InterviewSessionPage';
import ResultsPage from './pages/ResultsPage';
import HistoryPage from './pages/HistoryPage';
import ProfilePage from './pages/ProfilePage';

/**
 * IMPORT COMPONENTS
 */
import Navbar from './components/Navbar';
import PrivateRoute from './components/PrivateRoute';

/**
 * IMPORT CONTEXT PROVIDERS
 */
import { AuthProvider } from './context/AuthContext';

/**
 * ============================================
 * MAIN APP COMPONENT
 * ============================================
 */
const App: React.FC = () => {
  return (
    /**
     * AuthProvider wraps the entire app to provide authentication context
     * This makes user auth state available to all components via useAuth() hook
     */
    <AuthProvider>
      {/**
       * Router component enables navigation between pages
       * Uses browser history API for clean URLs
       */}
      <Router>
        {/**
         * GLOBAL LAYOUT STRUCTURE
         */}
        <div className="min-h-screen bg-neutral-50">
          {/**
           * NAVBAR
           * Appears on all pages
           * Shows different options based on authentication status
           */}
          <Navbar />

          {/**
           * MAIN CONTENT AREA
           * Contains all page routes
           */}
          <main className="pt-20 pb-12">
            <Routes>
              {/**
               * ============================================
               * PUBLIC ROUTES
               * ============================================
               * These routes are accessible to everyone (logged in or not)
               */}
              
              {/* Landing page - marketing/info page */}
              <Route path="/" element={<LandingPage />} />
              
              {/* Login page */}
              <Route path="/login" element={<LoginPage />} />
              
              {/* Signup/registration page */}
              <Route path="/signup" element={<SignupPage />} />

              {/**
               * ============================================
               * PRIVATE ROUTES
               * ============================================
               * These routes require user to be logged in
               * PrivateRoute component redirects to /login if not authenticated
               */}
              
              {/* Dashboard - main landing after login */}
              <Route
                path="/dashboard"
                element={
                  <PrivateRoute>
                    <DashboardPage />
                  </PrivateRoute>
                }
              />

              {/* Interview Setup - configure interview parameters */}
              <Route
                path="/interview/setup"
                element={
                  <PrivateRoute>
                    <InterviewSetupPage />
                  </PrivateRoute>
                }
              />

              {/* Interview Session - actual interview recording */}
              <Route
                path="/interview/session/:sessionId"
                element={
                  <PrivateRoute>
                    <InterviewSessionPage />
                  </PrivateRoute>
                }
              />

              {/* Results - view interview analysis and feedback */}
              <Route
                path="/results/:sessionId"
                element={
                  <PrivateRoute>
                    <ResultsPage />
                  </PrivateRoute>
                }
              />

              {/* History - past interview attempts */}
              <Route
                path="/history"
                element={
                  <PrivateRoute>
                    <HistoryPage />
                  </PrivateRoute>
                }
              />

              {/* Profile - user settings and subscription */}
              <Route
                path="/profile"
                element={
                  <PrivateRoute>
                    <ProfilePage />
                  </PrivateRoute>
                }
              />

              {/**
               * ============================================
               * CATCH-ALL ROUTE
               * ============================================
               * Redirect any unknown route to home page
               */}
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          </main>
        </div>

        {/**
         * ============================================
         * GLOBAL TOAST NOTIFICATIONS
         * ============================================
         * Displays success/error messages throughout the app
         * 
         * Usage in any component:
         * import toast from 'react-hot-toast';
         * toast.success('Login successful!');
         * toast.error('Something went wrong');
         */}
        <Toaster
          position="top-right"
          toastOptions={{
            // Default options for all toasts
            duration: 4000,
            style: {
              background: '#fff',
              color: '#111827',
              boxShadow: '0 4px 12px rgba(0, 0, 0, 0.15)',
              fontFamily: 'Poppins, system-ui, sans-serif',
            },
            // Success toast styling
            success: {
              iconTheme: {
                primary: '#16a34a',
                secondary: '#fff',
              },
            },
            // Error toast styling
            error: {
              iconTheme: {
                primary: '#dc2626',
                secondary: '#fff',
              },
            },
          }}
        />
      </Router>
    </AuthProvider>
  );
};

export default App;

/**
 * ============================================
 * NOTES FOR DEVELOPERS
 * ============================================
 * 
 * 1. ADDING NEW ROUTES:
 *    - Create page component in src/pages/
 *    - Import it at the top of this file
 *    - Add <Route> element in appropriate section
 *    - Wrap in <PrivateRoute> if authentication required
 * 
 * 2. AUTHENTICATION FLOW:
 *    - User lands on / (LandingPage)
 *    - Clicks "Login" → /login (LoginPage)
 *    - After successful login → /dashboard (DashboardPage)
 *    - AuthContext stores user data and JWT token
 *    - PrivateRoute checks if user is authenticated
 * 
 * 3. NAVIGATION:
 *    - Use Link component from react-router-dom
 *    - Example: <Link to="/dashboard">Go to Dashboard</Link>
 *    - Programmatic navigation: useNavigate() hook
 * 
 * 4. STATE MANAGEMENT:
 *    - Global state: Use Context API (AuthContext, etc.)
 *    - Local state: useState() hook
 *    - Server state: React Query (to be added later)
 * 
 * 5. STYLING:
 *    - Uses Tailwind CSS utility classes
 *    - Custom styles in index.css
 *    - Component-specific styles as needed
 * ============================================
 */
