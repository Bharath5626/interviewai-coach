// Date formatting helpers

import { format, formatDistanceToNow, differenceInDays } from 'date-fns';

export function formatDate(date: string | Date, pattern: string = 'MMM dd, yyyy'): string {
  return format(new Date(date), pattern);
}

export function formatDateTime(date: string | Date): string {
  return format(new Date(date), 'MMM dd, yyyy HH:mm');
}

export function timeAgo(date: string | Date): string {
  return formatDistanceToNow(new Date(date), { addSuffix: true });
}

export function dateDifference(start: string | Date, end: string | Date): number {
  return differenceInDays(new Date(end), new Date(start));
}

export function formatDuration(seconds: number): string {
  const mins = Math.floor(seconds / 60);
  const secs = Math.floor(seconds % 60);
  return `${mins}:${secs.toString().padStart(2, '0')}`;
}
