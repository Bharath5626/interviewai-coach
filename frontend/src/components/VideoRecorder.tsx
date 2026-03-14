// VideoRecorder - uses RecordRTC to capture video from webcam

import React, { useRef, useState, useCallback, useEffect } from 'react';
import RecordRTC from 'recordrtc';
import { Video, Circle, Square, Pause, Play } from 'lucide-react';
import Button from './Button';

interface VideoRecorderProps {
  onRecordingComplete: (blob: Blob) => void;
  maxDuration?: number; // seconds
  disabled?: boolean;
}

const VideoRecorder: React.FC<VideoRecorderProps> = ({
  onRecordingComplete,
  maxDuration = 300,
  disabled = false,
}) => {
  const videoRef = useRef<HTMLVideoElement>(null);
  const recorderRef = useRef<RecordRTC | null>(null);
  const streamRef = useRef<MediaStream | null>(null);
  const timerRef = useRef<NodeJS.Timeout | null>(null);

  const [isRecording, setIsRecording] = useState(false);
  const [isPaused, setIsPaused] = useState(false);
  const [isCameraReady, setIsCameraReady] = useState(false);
  const [elapsed, setElapsed] = useState(0);
  const [error, setError] = useState<string | null>(null);

  const formatTime = (seconds: number) => {
    const m = Math.floor(seconds / 60).toString().padStart(2, '0');
    const s = (seconds % 60).toString().padStart(2, '0');
    return `${m}:${s}`;
  };

  const startCamera = useCallback(async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { width: 1280, height: 720, facingMode: 'user' },
        audio: true,
      });
      streamRef.current = stream;
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        videoRef.current.muted = true;
        await videoRef.current.play();
      }
      setIsCameraReady(true);
      setError(null);
    } catch (err) {
      setError('Camera access denied. Please allow camera and microphone permissions.');
      console.error('Camera error:', err);
    }
  }, []);

  const stopCamera = useCallback(() => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach((track) => track.stop());
      streamRef.current = null;
    }
    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }
    setIsCameraReady(false);
  }, []);

  const startRecording = useCallback(() => {
    if (!streamRef.current) return;

    const recorder = new RecordRTC(streamRef.current, {
      type: 'video',
      mimeType: 'video/webm;codecs=vp9',
      disableLogs: true,
    });

    recorder.startRecording();
    recorderRef.current = recorder;
    setIsRecording(true);
    setIsPaused(false);
    setElapsed(0);

    timerRef.current = setInterval(() => {
      setElapsed((prev) => {
        if (prev + 1 >= maxDuration) {
          stopRecording();
          return prev;
        }
        return prev + 1;
      });
    }, 1000);
  }, [maxDuration]);

  const stopRecording = useCallback(() => {
    if (timerRef.current) {
      clearInterval(timerRef.current);
      timerRef.current = null;
    }

    if (recorderRef.current) {
      recorderRef.current.stopRecording(() => {
        const blob = recorderRef.current!.getBlob();
        onRecordingComplete(blob);
        recorderRef.current = null;
      });
    }

    setIsRecording(false);
    setIsPaused(false);
  }, [onRecordingComplete]);

  const togglePause = useCallback(() => {
    if (!recorderRef.current) return;
    if (isPaused) {
      recorderRef.current.resumeRecording();
      timerRef.current = setInterval(() => {
        setElapsed((prev) => prev + 1);
      }, 1000);
    } else {
      recorderRef.current.pauseRecording();
      if (timerRef.current) {
        clearInterval(timerRef.current);
        timerRef.current = null;
      }
    }
    setIsPaused(!isPaused);
  }, [isPaused]);

  useEffect(() => {
    return () => {
      stopCamera();
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [stopCamera]);

  return (
    <div className="space-y-4">
      <div className="relative rounded-2xl overflow-hidden bg-black aspect-video shadow-lg">
        <video
          ref={videoRef}
          className="w-full h-full object-cover mirror"
          style={{ transform: 'scaleX(-1)' }}
        />
        {!isCameraReady && (
          <div className="absolute inset-0 flex items-center justify-center text-white">
            <div className="text-center space-y-2">
              <Video className="w-12 h-12 mx-auto opacity-50" />
              <p className="text-sm opacity-70">Camera preview</p>
            </div>
          </div>
        )}
        {isRecording && (
          <div className="absolute top-4 right-4 flex items-center space-x-2 bg-black bg-opacity-70 rounded-full px-4 py-2">
            <div className="w-3 h-3 bg-red-600 rounded-full animate-pulse" />
            <span className="text-white text-sm font-mono">
              {formatTime(elapsed)} / {formatTime(maxDuration)}
            </span>
          </div>
        )}
      </div>

      {error && (
        <p className="text-red-500 text-sm text-center">{error}</p>
      )}

      <div className="flex items-center justify-center space-x-3">
        {!isCameraReady ? (
          <Button onClick={startCamera} disabled={disabled}>
            <Video className="w-4 h-4 mr-2" /> Start Camera
          </Button>
        ) : !isRecording ? (
          <>
            <Button variant="danger" onClick={startRecording} disabled={disabled}>
              <Circle className="w-4 h-4 mr-2 fill-current" /> Record
            </Button>
            <Button variant="outline" onClick={stopCamera}>
              Stop Camera
            </Button>
          </>
        ) : (
          <>
            <Button variant="outline" onClick={togglePause}>
              {isPaused ? <Play className="w-4 h-4 mr-2" /> : <Pause className="w-4 h-4 mr-2" />}
              {isPaused ? 'Resume' : 'Pause'}
            </Button>
            <Button variant="danger" onClick={stopRecording}>
              <Square className="w-4 h-4 mr-2 fill-current" /> Stop
            </Button>
          </>
        )}
      </div>
    </div>
  );
};

export default VideoRecorder;
