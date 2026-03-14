// Interview Context - manages current interview session state

import React, { createContext, useState, useContext, useCallback, ReactNode } from 'react';
import { InterviewSession, InterviewSetup } from '../types/interview';
import interviewService from '../services/interviewService';
import analysisService from '../services/analysisService';

interface InterviewContextType {
  session: InterviewSession | null;
  isLoading: boolean;
  error: string | null;
  startSession: (setup: InterviewSetup) => Promise<string | null>;
  uploadAnswer: (questionIndex: number, videoBlob: Blob) => Promise<boolean>;
  refreshStatus: () => Promise<void>;
  triggerAnalysis: () => Promise<void>;
  clearSession: () => void;
}

export const InterviewContext = createContext<InterviewContextType | null>(null);

export const InterviewProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [session, setSession] = useState<InterviewSession | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const startSession = useCallback(async (setup: InterviewSetup): Promise<string | null> => {
    setIsLoading(true);
    setError(null);
    try {
      const result = await interviewService.startInterview(setup);
      if (result.success) {
        setSession(result.session);
        return result.session_id;
      }
      return null;
    } catch (err) {
      setError('Failed to start interview session');
      return null;
    } finally {
      setIsLoading(false);
    }
  }, []);

  const uploadAnswer = useCallback(async (questionIndex: number, videoBlob: Blob): Promise<boolean> => {
    if (!session) return false;
    setIsLoading(true);
    try {
      const result = await interviewService.uploadAnswer(session.id, questionIndex, videoBlob);
      if (result.success) {
        // Refresh session status
        const statusResult = await interviewService.getStatus(session.id);
        if (statusResult.success) {
          setSession(statusResult.session);
        }
        return true;
      }
      return false;
    } catch (err) {
      setError('Failed to upload answer');
      return false;
    } finally {
      setIsLoading(false);
    }
  }, [session]);

  const refreshStatus = useCallback(async () => {
    if (!session) return;
    try {
      const result = await interviewService.getStatus(session.id);
      if (result.success) {
        setSession(result.session);
      }
    } catch (err) {
      console.error('Failed to refresh status:', err);
    }
  }, [session]);

  const triggerAnalysis = useCallback(async () => {
    if (!session) return;
    try {
      await analysisService.triggerAnalysis(session.id);
    } catch (err) {
      setError('Failed to trigger analysis');
    }
  }, [session]);

  const clearSession = useCallback(() => {
    setSession(null);
    setError(null);
  }, []);

  return (
    <InterviewContext.Provider
      value={{
        session,
        isLoading,
        error,
        startSession,
        uploadAnswer,
        refreshStatus,
        triggerAnalysis,
        clearSession,
      }}
    >
      {children}
    </InterviewContext.Provider>
  );
};

export function useInterview() {
  const context = useContext(InterviewContext);
  if (!context) {
    throw new Error('useInterview must be used within an InterviewProvider');
  }
  return context;
}
