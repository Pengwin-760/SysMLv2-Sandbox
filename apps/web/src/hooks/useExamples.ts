import { useState, useCallback } from 'react';
import { examplesApi } from '../api/examples';
import type { FileInfo } from '../types/api';

export const useExamples = () => {
  const [examples, setExamples] = useState<FileInfo[]>([]);
  const [libraryFiles, setLibraryFiles] = useState<FileInfo[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadExamples = useCallback(async (type: 'sysml' | 'kerml') => {
    setLoading(true);
    setError(null);
    try {
      const data = await examplesApi.list(type);
      setExamples(data);
    } catch (err: any) {
      setError(err.message || 'Failed to load examples');
      console.error('Load examples error:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const loadLibrary = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await examplesApi.listLibrary();
      setLibraryFiles(data);
    } catch (err: any) {
      setError(err.message || 'Failed to load library');
      console.error('Load library error:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const readExample = useCallback(async (path: string, type: 'sysml' | 'kerml') => {
    setLoading(true);
    setError(null);
    try {
      const response = await examplesApi.read(path, type);
      return response.content;
    } catch (err: any) {
      setError(err.message || 'Failed to read example');
      console.error('Read example error:', err);
      return null;
    } finally {
      setLoading(false);
    }
  }, []);

  const copyExample = useCallback(
    async (sourcePath: string, destPath: string, sourceType: 'example' | 'library') => {
      setLoading(true);
      setError(null);
      try {
        await examplesApi.copy(sourcePath, destPath, sourceType);
        return true;
      } catch (err: any) {
        setError(err.message || 'Failed to copy example');
        console.error('Copy example error:', err);
        return false;
      } finally {
        setLoading(false);
      }
    },
    []
  );

  return {
    examples,
    libraryFiles,
    loading,
    error,
    loadExamples,
    loadLibrary,
    readExample,
    copyExample,
  };
};
