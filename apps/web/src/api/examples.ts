import apiClient from './client';
import type {
  ExampleAvailableResponse,
  FileInfo,
  ExampleReadResponse,
  ExampleCopyResponse,
} from '../types/api';

export const examplesApi = {
  checkAvailable: async (): Promise<ExampleAvailableResponse> => {
    const response = await apiClient.get('/examples/available');
    return response.data;
  },

  list: async (exampleType: 'sysml' | 'kerml'): Promise<FileInfo[]> => {
    const response = await apiClient.get('/examples/list', {
      params: { example_type: exampleType },
    });
    return response.data;
  },

  listLibrary: async (): Promise<FileInfo[]> => {
    const response = await apiClient.get('/examples/library/list');
    return response.data;
  },

  read: async (path: string, type: 'sysml' | 'kerml'): Promise<ExampleReadResponse> => {
    const response = await apiClient.post('/examples/read', { path, type });
    return response.data;
  },

  copy: async (
    sourcePath: string,
    destPath: string,
    sourceType: 'example' | 'library'
  ): Promise<ExampleCopyResponse> => {
    const response = await apiClient.post('/examples/copy', {
      source_path: sourcePath,
      dest_path: destPath,
      source_type: sourceType,
    });
    return response.data;
  },
};
