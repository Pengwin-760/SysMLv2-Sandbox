import apiClient from './client';
import type {
  FileListResponse,
  FileReadResponse,
  FileSaveResponse,
  FileCreateResponse,
  FileRenameResponse,
  FileDeleteResponse,
} from '../types/api';

export const filesApi = {
  list: async (directory?: string): Promise<FileListResponse> => {
    const params = directory ? { directory } : {};
    const response = await apiClient.get('/files/list', { params });
    return response.data;
  },

  read: async (path: string): Promise<FileReadResponse> => {
    const response = await apiClient.post('/files/read', { path });
    return response.data;
  },

  save: async (path: string, content: string): Promise<FileSaveResponse> => {
    const response = await apiClient.post('/files/save', { path, content });
    return response.data;
  },

  create: async (
    path: string,
    type: 'file' | 'directory',
    content?: string
  ): Promise<FileCreateResponse> => {
    const response = await apiClient.post('/files/create', { path, type, content });
    return response.data;
  },

  rename: async (oldPath: string, newPath: string): Promise<FileRenameResponse> => {
    const response = await apiClient.post('/files/rename', {
      old_path: oldPath,
      new_path: newPath,
    });
    return response.data;
  },

  delete: async (path: string): Promise<FileDeleteResponse> => {
    const response = await apiClient.post('/files/delete', { path });
    return response.data;
  },
};
