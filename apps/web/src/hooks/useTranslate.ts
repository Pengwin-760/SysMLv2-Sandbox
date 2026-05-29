import { useState, useCallback, useEffect, useRef } from 'react';
import { translateApi } from '../api/translate';
import type { TranslateResponse } from '../types/api';

export const useTranslate = (content: string | null, autoParseDelay: number = 1000) => {
  const [translateResult, setTranslateResult] = useState<TranslateResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const debounceTimer = useRef<NodeJS.Timeout | null>(null);

  const parseContent = useCallback(async (text: string, includeGraph: boolean = true) => {
    if (!text.trim()) {
      setTranslateResult(null);
      return;
    }

    setLoading(true);
    setError(null);
    try {
      const result = await translateApi.parse(text, includeGraph, false);
      setTranslateResult(result);
    } catch (err: any) {
      setError(err.message || 'Failed to parse content');
      console.error('Parse error:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (debounceTimer.current) {
      clearTimeout(debounceTimer.current);
    }

    if (content && content.trim()) {
      debounceTimer.current = setTimeout(() => {
        parseContent(content);
      }, autoParseDelay);
    } else {
      setTranslateResult(null);
    }

    return () => {
      if (debounceTimer.current) {
        clearTimeout(debounceTimer.current);
      }
    };
  }, [content, autoParseDelay, parseContent]);

  const manualParse = useCallback(() => {
    if (content) {
      parseContent(content);
    }
  }, [content, parseContent]);

  return {
    translateResult,
    loading,
    error,
    manualParse,
  };
};
