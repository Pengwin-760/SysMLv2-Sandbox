import { useState, useCallback } from 'react';
import { filesApi } from '../api/files';
import type { FileInfo, FileListResponse } from '../types/api';
import type { EditorFile } from '../types/editor';

export const useFileManager = () => {
  const [files, setFiles] = useState<FileInfo[]>([]);
  const [currentFile, setCurrentFile] = useState<EditorFile | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadFiles = useCallback(async (directory?: string) => {
    setLoading(true);
    setError(null);
    try {
      const response: FileListResponse = await filesApi.list(directory);
      setFiles(response.files);
    } catch (err: any) {
      setError(err.message || 'Failed to load files');
      console.error('Load files error:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const openFile = useCallback(async (path: string) => {
    setLoading(true);
    setError(null);
    try {
      const response = await filesApi.read(path);
      setCurrentFile({
        path: response.path,
        content: response.content,
        isDirty: false,
        isReadOnly: false,
      });
    } catch (err: any) {
      setError(err.message || 'Failed to open file');
      console.error('Open file error:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const saveFile = useCallback(async (path: string, content: string) => {
    setLoading(true);
    setError(null);
    try {
      await filesApi.save(path, content);
      if (currentFile && currentFile.path === path) {
        setCurrentFile({ ...currentFile, content, isDirty: false });
      }
      return true;
    } catch (err: any) {
      setError(err.message || 'Failed to save file');
      console.error('Save file error:', err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [currentFile]);

  const createFile = useCallback(async (path: string, content: string = '') => {
    setLoading(true);
    setError(null);
    try {
      await filesApi.create(path, 'file', content);
      await loadFiles();
      return true;
    } catch (err: any) {
      setError(err.message || 'Failed to create file');
      console.error('Create file error:', err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [loadFiles]);

  const createFolder = useCallback(async (path: string) => {
    setLoading(true);
    setError(null);
    try {
      await filesApi.create(path, 'directory');
      await loadFiles();
      return true;
    } catch (err: any) {
      setError(err.message || 'Failed to create folder');
      console.error('Create folder error:', err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [loadFiles]);

  const renameFile = useCallback(async (oldPath: string, newPath: string) => {
    setLoading(true);
    setError(null);
    try {
      await filesApi.rename(oldPath, newPath);
      await loadFiles();
      if (currentFile && currentFile.path === oldPath) {
        setCurrentFile({ ...currentFile, path: newPath });
      }
      return true;
    } catch (err: any) {
      setError(err.message || 'Failed to rename');
      console.error('Rename error:', err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [loadFiles, currentFile]);

  const deleteFile = useCallback(async (path: string) => {
    setLoading(true);
    setError(null);
    try {
      await filesApi.delete(path);
      await loadFiles();
      if (currentFile && currentFile.path === path) {
        setCurrentFile(null);
      }
      return true;
    } catch (err: any) {
      setError(err.message || 'Failed to delete');
      console.error('Delete error:', err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [loadFiles, currentFile]);

  const updateCurrentFileContent = useCallback((content: string) => {
    if (currentFile) {
      setCurrentFile({ ...currentFile, content, isDirty: true });
    }
  }, [currentFile]);

  const closeFile = useCallback(() => {
    setCurrentFile(null);
  }, []);

  return {
    files,
    currentFile,
    loading,
    error,
    loadFiles,
    openFile,
    saveFile,
    createFile,
    createFolder,
    renameFile,
    deleteFile,
    updateCurrentFileContent,
    closeFile,
  };
};
