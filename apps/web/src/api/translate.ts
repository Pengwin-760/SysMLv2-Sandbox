import apiClient from './client';
import type { TranslateResponse, DiagnosticsResponse } from '../types/api';

export const translateApi = {
  parse: async (
    content: string,
    includeGraph: boolean = true,
    includeMermaid: boolean = false
  ): Promise<TranslateResponse> => {
    const response = await apiClient.post('/translate/parse', {
      content,
      include_graph: includeGraph,
      include_mermaid: includeMermaid,
    });
    return response.data;
  },

  diagnose: async (
    content: string,
    filePath?: string
  ): Promise<DiagnosticsResponse> => {
    const response = await apiClient.post('/translate/diagnose', {
      content,
      file_path: filePath,
    });
    return response.data;
  },
};
