import { AlertCircle, AlertTriangle, Info } from 'lucide-react';
import type { Diagnostic } from '../../types/api';

interface DiagnosticsViewProps {
  diagnostics: Diagnostic[];
  onLineClick?: (line: number) => void;
}

export const DiagnosticsView: React.FC<DiagnosticsViewProps> = ({
  diagnostics,
  onLineClick,
}) => {
  const getIcon = (severity: string) => {
    switch (severity) {
      case 'error':
        return <AlertCircle className="w-4 h-4 text-red-500" />;
      case 'warning':
        return <AlertTriangle className="w-4 h-4 text-yellow-500" />;
      case 'info':
        return <Info className="w-4 h-4 text-blue-500" />;
      default:
        return null;
    }
  };

  const errorCount = diagnostics.filter((d) => d.severity === 'error').length;
  const warningCount = diagnostics.filter((d) => d.severity === 'warning').length;
  const infoCount = diagnostics.filter((d) => d.severity === 'info').length;

  if (diagnostics.length === 0) {
    return (
      <div className="flex items-center justify-center h-full text-gray-500 text-sm">
        No diagnostics
      </div>
    );
  }

  return (
    <div className="flex flex-col h-full">
      <div className="flex gap-4 px-3 py-2 border-b border-gray-200 bg-gray-50 text-xs">
        {errorCount > 0 && (
          <span className="flex items-center gap-1 text-red-600">
            <AlertCircle className="w-3 h-3" />
            {errorCount} {errorCount === 1 ? 'error' : 'errors'}
          </span>
        )}
        {warningCount > 0 && (
          <span className="flex items-center gap-1 text-yellow-600">
            <AlertTriangle className="w-3 h-3" />
            {warningCount} {warningCount === 1 ? 'warning' : 'warnings'}
          </span>
        )}
        {infoCount > 0 && (
          <span className="flex items-center gap-1 text-blue-600">
            <Info className="w-3 h-3" />
            {infoCount} {infoCount === 1 ? 'info' : 'info'}
          </span>
        )}
      </div>

      <div className="flex-1 overflow-auto">
        {diagnostics.map((diagnostic, index) => (
          <div
            key={index}
            className="flex items-start gap-2 px-3 py-2 border-b border-gray-100 hover:bg-gray-50 cursor-pointer"
            onClick={() => {
              if (diagnostic.line && onLineClick) {
                onLineClick(diagnostic.line);
              }
            }}
          >
            {getIcon(diagnostic.severity)}
            <div className="flex-1 min-w-0">
              <div className="text-sm text-gray-800">{diagnostic.message}</div>
              <div className="text-xs text-gray-500 mt-1">
                {diagnostic.line !== null && `Line ${diagnostic.line}`}
                {diagnostic.column !== null && `:${diagnostic.column}`}
                {' • '}
                {diagnostic.source}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
