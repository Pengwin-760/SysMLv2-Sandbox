import apiClient from './client';

export interface EventCreate {
  event_type: string;
  file_path?: string;
  payload?: any;
}

export interface SessionMetrics {
  session_duration_seconds: number;
  files_opened: number;
  files_saved: number;
  files_created: number;
  translate_attempts: number;
  diagnostics_count: number;
  clean_parse_ratio: number;
}

export interface Pattern {
  id: number;
  title: string;
  category: string;
  purpose?: string;
  sysml_file_path?: string;
  cameo_equivalent?: string;
  what_worked?: string;
  what_was_confusing?: string;
  questions_for_team?: string;
  reusable_snippet?: string;
  tags?: string;
  created_at: string;
  updated_at: string;
}

export interface PatternCreate {
  title: string;
  category: string;
  purpose?: string;
  sysml_file_path?: string;
  cameo_equivalent?: string;
  what_worked?: string;
  what_was_confusing?: string;
  questions_for_team?: string;
  reusable_snippet?: string;
  tags?: string;
}

export interface Experiment {
  id: number;
  title: string;
  goal?: string;
  sysml_file_paths?: string;
  result_status: 'planned' | 'in_progress' | 'successful' | 'partially_successful' | 'failed' | 'unclear';
  what_worked?: string;
  issues_found?: string;
  questions_for_team?: string;
  next_steps?: string;
  created_at: string;
  updated_at: string;
}

export interface ExperimentCreate {
  title: string;
  goal?: string;
  sysml_file_paths?: string;
  result_status?: 'planned' | 'in_progress' | 'successful' | 'partially_successful' | 'failed' | 'unclear';
  what_worked?: string;
  issues_found?: string;
  questions_for_team?: string;
  next_steps?: string;
}

export interface Snippet {
  id: number;
  title: string;
  category: string;
  description?: string;
  body: string;
  placeholders?: Record<string, string>;
  tags?: string;
  source: 'official' | 'user' | 'experimental' | 'work-pattern';
  created_at: string;
  updated_at: string;
}

export interface SnippetCreate {
  title: string;
  category: string;
  description?: string;
  body: string;
  placeholders?: Record<string, string>;
  tags?: string;
  source?: 'official' | 'user' | 'experimental' | 'work-pattern';
}

export const labApi = {
  // Events and Metrics
  logEvent: async (event: EventCreate) => {
    const response = await apiClient.post('/api/lab/events', event);
    return response.data;
  },

  getSessionMetrics: async (hoursAgo: number = 8): Promise<SessionMetrics> => {
    const response = await apiClient.get('/api/lab/metrics/session', {
      params: { hours_ago: hoursAgo }
    });
    return response.data;
  },

  getWorkspaceMetrics: async () => {
    const response = await apiClient.get('/api/lab/metrics/workspace');
    return response.data;
  },

  // Patterns
  getPatterns: async (): Promise<Pattern[]> => {
    const response = await apiClient.get('/api/lab/patterns');
    return response.data;
  },

  createPattern: async (pattern: PatternCreate): Promise<Pattern> => {
    const response = await apiClient.post('/api/lab/patterns', pattern);
    return response.data;
  },

  updatePattern: async (id: number, pattern: Partial<PatternCreate>): Promise<Pattern> => {
    const response = await apiClient.put(`/api/lab/patterns/${id}`, pattern);
    return response.data;
  },

  deletePattern: async (id: number) => {
    const response = await apiClient.delete(`/api/lab/patterns/${id}`);
    return response.data;
  },

  // Experiments
  getExperiments: async (): Promise<Experiment[]> => {
    const response = await apiClient.get('/api/lab/experiments');
    return response.data;
  },

  createExperiment: async (experiment: ExperimentCreate): Promise<Experiment> => {
    const response = await apiClient.post('/api/lab/experiments', experiment);
    return response.data;
  },

  updateExperiment: async (id: number, experiment: Partial<ExperimentCreate>): Promise<Experiment> => {
    const response = await apiClient.put(`/api/lab/experiments/${id}`, experiment);
    return response.data;
  },

  deleteExperiment: async (id: number) => {
    const response = await apiClient.delete(`/api/lab/experiments/${id}`);
    return response.data;
  },

  // Snippets
  getSnippets: async (): Promise<Snippet[]> => {
    const response = await apiClient.get('/api/lab/snippets');
    return response.data;
  },

  createSnippet: async (snippet: SnippetCreate): Promise<Snippet> => {
    const response = await apiClient.post('/api/lab/snippets', snippet);
    return response.data;
  },

  renderSnippet: async (snippetId: number, values: Record<string, string>) => {
    const response = await apiClient.post('/api/lab/snippets/render', {
      snippet_id: snippetId,
      values
    });
    return response.data;
  },
};
