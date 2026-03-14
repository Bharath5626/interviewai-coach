// Miscellaneous helper functions

export function capitalizeFirstLetter(str: string): string {
  if (!str) return '';
  return str.charAt(0).toUpperCase() + str.slice(1);
}

export function truncateText(text: string, maxLength: number = 100): string {
  if (text.length <= maxLength) return text;
  return text.slice(0, maxLength) + '...';
}

export function getScoreLabel(score: number): string {
  if (score >= 90) return 'Excellent';
  if (score >= 75) return 'Good';
  if (score >= 60) return 'Average';
  if (score >= 40) return 'Needs Improvement';
  return 'Poor';
}

export function getScoreColor(score: number): string {
  if (score >= 90) return 'text-success-600';
  if (score >= 75) return 'text-primary-600';
  if (score >= 60) return 'text-warning-600';
  return 'text-error-600';
}

export function getGradeBadgeColor(grade: string): string {
  switch (grade) {
    case 'A': return 'badge-success';
    case 'B': return 'badge-primary';
    case 'C': return 'badge-warning';
    case 'D': case 'F': return 'badge-error';
    default: return 'badge-primary';
  }
}

export function formatPercentage(value: number): string {
  return `${Math.round(value)}%`;
}

export function classNames(...classes: (string | undefined | null | false)[]): string {
  return classes.filter(Boolean).join(' ');
}

export function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}
