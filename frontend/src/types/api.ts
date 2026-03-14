// API response TypeScript types

export interface APIResponse<T = unknown> {
  success: boolean;
  message?: string;
  data?: T;
}

export interface APIError {
  success: false;
  message: string;
  detail?: string;
  errors?: Array<{
    loc: string[];
    msg: string;
    type: string;
  }>;
}

export interface PaginatedResponse<T> {
  success: boolean;
  items?: T[];
  total: number;
  page: number;
  limit: number;
  total_pages: number;
}
