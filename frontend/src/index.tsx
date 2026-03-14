/**
 * ============================================
 * FRONTEND APPLICATION ENTRY POINT
 * ============================================
 * This is the first file that runs when the React app starts
 * It renders the root App component into the HTML DOM
 * 
 * FILE PURPOSE:
 * - Initialize React application
 * - Mount App component to DOM
 * - Setup global styles and configurations
 * 
 * WORKFLOW:
 * 1. Import necessary React libraries
 * 2. Import root App component
 * 3. Import global CSS styles
 * 4. Render App into index.html's root div
 * ============================================
 */

import React from 'react';
import ReactDOM from 'react-dom/client';

// Import global CSS (includes Tailwind directives)
import './index.css';

// Import main App component
import App from './App';

/**
 * Get the root DOM element from index.html
 * This is where our entire React app will be rendered
 */
const rootElement = document.getElementById('root');

if (!rootElement) {
  throw new Error('Failed to find the root element. Check your index.html file.');
}

/**
 * Create React root and render the App
 * 
 * React.StrictMode:
 * - Highlights potential problems in the application
 * - Activates additional checks and warnings (development only)
 * - Does NOT render any visible UI
 * - Helps identify unsafe lifecycles, legacy API usage, etc.
 */
const root = ReactDOM.createRoot(rootElement);

root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);

/**
 * ============================================
 * PERFORMANCE MONITORING (Optional)
 * ============================================
 * You can add web vitals reporting here to measure
 * real user performance metrics
 * 
 * Uncomment below to enable:
 */
// import reportWebVitals from './reportWebVitals';
// reportWebVitals(console.log);

/**
 * ============================================
 * SERVICE WORKER (Optional - for PWA)
 * ============================================
 * If you want to make this a Progressive Web App (PWA)
 * that works offline, uncomment and configure service worker
 * 
 * Note: Service workers require HTTPS in production
 */
// import * as serviceWorkerRegistration from './serviceWorkerRegistration';
// serviceWorkerRegistration.register();
