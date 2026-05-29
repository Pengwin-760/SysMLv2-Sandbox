import { useState } from 'react';
import { OutlineView } from './OutlineView';
import { GraphView } from './GraphView';
import { DiagnosticsView } from './DiagnosticsView';
import type { TranslateResponse } from '../../types/api';

interface ModelViewerProps {
  translateResult: TranslateResponse | null;
  loading: boolean;
}

type ViewTab = 'outline' | 'graph' | 'diagnostics' | 'json';

export const ModelViewer: React.FC<ModelViewerProps> = ({ translateResult, loading }) => {
  const [activeTab, setActiveTab] = useState<ViewTab>('outline');

  const tabs: { id: ViewTab; label: string; badge?: number }[] = [
    { id: 'outline', label: 'Outline' },
    { id: 'graph', label: 'Graph' },
    {
      id: 'diagnostics',
      label: 'Diagnostics',
      badge: translateResult?.diagnostics.length || 0,
    },
    { id: 'json', label: 'JSON' },
  ];

  const renderContent = () => {
    if (loading) {
      return (
        <div className="flex items-center justify-center h-full text-gray-500 text-sm">
          Parsing...
        </div>
      );
    }

    if (!translateResult) {
      return (
        <div className="flex items-center justify-center h-full text-gray-500 text-sm">
          No model data. Open a file and click Validate.
        </div>
      );
    }

    switch (activeTab) {
      case 'outline':
        return <OutlineView outline={translateResult.outline} />;
      case 'graph':
        return <GraphView graphData={translateResult.graph} />;
      case 'diagnostics':
        return <DiagnosticsView diagnostics={translateResult.diagnostics} />;
      case 'json':
        return (
          <pre className="p-4 text-xs overflow-auto h-full bg-gray-50">
            {JSON.stringify(translateResult.raw_json, null, 2)}
          </pre>
        );
      default:
        return null;
    }
  };

  return (
    <div className="flex flex-col h-full bg-white border-l border-gray-200">
      <div className="flex items-center border-b border-gray-200 bg-gray-50">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`px-4 py-2 text-sm font-medium border-b-2 ${
              activeTab === tab.id
                ? 'border-blue-500 text-blue-600'
                : 'border-transparent text-gray-600 hover:text-gray-800'
            }`}
          >
            {tab.label}
            {tab.badge !== undefined && tab.badge > 0 && (
              <span className="ml-2 px-1.5 py-0.5 text-xs bg-red-100 text-red-600 rounded-full">
                {tab.badge}
              </span>
            )}
          </button>
        ))}
      </div>

      <div className="flex-1 overflow-hidden">{renderContent()}</div>
    </div>
  );
};
