import { useState, useEffect } from 'react';
import { BarChart3, BookOpen, Flask, Code2, FolderOpen } from 'lucide-react';
import { labApi, SessionMetrics, Pattern, Experiment, Snippet } from '../../api/lab';

export const EvaluationLab: React.FC = () => {
  const [activeTab, setActiveTab] = useState<'metrics' | 'patterns' | 'experiments' | 'snippets' | 'workspace'>('metrics');
  const [sessionMetrics, setSessionMetrics] = useState<SessionMetrics | null>(null);
  const [patterns, setPatterns] = useState<Pattern[]>([]);
  const [experiments, setExperiments] = useState<Experiment[]>([]);
  const [snippets, setSnippets] = useState<Snippet[]>([]);
  const [workspaceMetrics, setWorkspaceMetrics] = useState<any>(null);

  useEffect(() => {
    loadMetrics();
    loadPatterns();
    loadExperiments();
    loadSnippets();
  }, []);

  const loadMetrics = async () => {
    try {
      const metrics = await labApi.getSessionMetrics();
      setSessionMetrics(metrics);
      const wsMetrics = await labApi.getWorkspaceMetrics();
      setWorkspaceMetrics(wsMetrics);
    } catch (error) {
      console.error('Failed to load metrics:', error);
    }
  };

  const loadPatterns = async () => {
    try {
      const data = await labApi.getPatterns();
      setPatterns(data);
    } catch (error) {
      console.error('Failed to load patterns:', error);
    }
  };

  const loadExperiments = async () => {
    try {
      const data = await labApi.getExperiments();
      setExperiments(data);
    } catch (error) {
      console.error('Failed to load experiments:', error);
    }
  };

  const loadSnippets = async () => {
    try {
      const data = await labApi.getSnippets();
      setSnippets(data);
    } catch (error) {
      console.error('Failed to load snippets:', error);
    }
  };

  const renderMetrics = () => (
    <div className="p-6 space-y-4">
      <h2 className="text-2xl font-bold mb-4">Session Metrics</h2>
      {sessionMetrics && (
        <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
          <MetricCard title="Files Opened" value={sessionMetrics.files_opened} />
          <MetricCard title="Files Saved" value={sessionMetrics.files_saved} />
          <MetricCard title="Files Created" value={sessionMetrics.files_created} />
          <MetricCard title="Parse Attempts" value={sessionMetrics.translate_attempts} />
          <MetricCard title="Diagnostics" value={sessionMetrics.diagnostics_count} />
          <MetricCard title="Clean Parse %" value={`${(sessionMetrics.clean_parse_ratio * 100).toFixed(0)}%`} />
        </div>
      )}

      {workspaceMetrics && (
        <>
          <h2 className="text-2xl font-bold mt-8 mb-4">Workspace Summary</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <MetricCard title="Total Files" value={workspaceMetrics.summary.total_files} />
            <MetricCard title="Packages" value={workspaceMetrics.summary.packages} />
            <MetricCard title="Parts" value={workspaceMetrics.summary.parts} />
            <MetricCard title="Requirements" value={workspaceMetrics.summary.requirements} />
            <MetricCard title="Connections" value={workspaceMetrics.summary.connections} />
            <MetricCard title="Actions" value={workspaceMetrics.summary.actions} />
            <MetricCard title="Complexity" value={workspaceMetrics.complexity.complexity_score} />
            <MetricCard title="Status" value={workspaceMetrics.complexity.interpretation} />
          </div>
          <p className="text-xs text-gray-500 mt-2">{workspaceMetrics.complexity.note}</p>
        </>
      )}
    </div>
  );

  const renderPatterns = () => (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Pattern Notebook</h2>
      <p className="text-gray-600 mb-4">Document SysML v2 patterns you discover.</p>
      <div className="grid gap-4">
        {patterns.length === 0 ? (
          <div className="text-center text-gray-500 py-8">
            No patterns yet. Create one to document your learnings!
          </div>
        ) : (
          patterns.map(pattern => (
            <div key={pattern.id} className="border rounded-lg p-4 hover:shadow-md transition-shadow">
              <div className="flex justify-between items-start mb-2">
                <h3 className="font-semibold text-lg">{pattern.title}</h3>
                <span className="px-2 py-1 bg-blue-100 text-blue-700 text-xs rounded">{pattern.category}</span>
              </div>
              {pattern.purpose && <p className="text-gray-700 mb-2">{pattern.purpose}</p>}
              {pattern.what_worked && (
                <div className="mb-2">
                  <span className="text-sm font-medium text-green-700">✓ What worked:</span>
                  <p className="text-sm text-gray-600">{pattern.what_worked}</p>
                </div>
              )}
              {pattern.what_was_confusing && (
                <div className="mb-2">
                  <span className="text-sm font-medium text-yellow-700">? Confusing:</span>
                  <p className="text-sm text-gray-600">{pattern.what_was_confusing}</p>
                </div>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );

  const renderExperiments = () => (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Experiment Tracker</h2>
      <p className="text-gray-600 mb-4">Track modeling experiments and their outcomes.</p>
      <div className="grid gap-4">
        {experiments.length === 0 ? (
          <div className="text-center text-gray-500 py-8">
            No experiments yet. Start tracking your modeling experiments!
          </div>
        ) : (
          experiments.map(exp => (
            <div key={exp.id} className="border rounded-lg p-4 hover:shadow-md transition-shadow">
              <div className="flex justify-between items-start mb-2">
                <h3 className="font-semibold text-lg">{exp.title}</h3>
                <StatusBadge status={exp.result_status} />
              </div>
              {exp.goal && <p className="text-gray-700 mb-2"><strong>Goal:</strong> {exp.goal}</p>}
              {exp.what_worked && (
                <div className="mb-2">
                  <span className="text-sm font-medium text-green-700">✓ Worked:</span>
                  <p className="text-sm text-gray-600">{exp.what_worked}</p>
                </div>
              )}
              {exp.issues_found && (
                <div className="mb-2">
                  <span className="text-sm font-medium text-red-700">✗ Issues:</span>
                  <p className="text-sm text-gray-600">{exp.issues_found}</p>
                </div>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );

  const renderSnippets = () => (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Snippet Library</h2>
      <p className="text-gray-600 mb-4">Reusable SysML v2 code templates.</p>
      <div className="grid gap-4">
        {snippets.map(snippet => (
          <div key={snippet.id} className="border rounded-lg p-4 hover:shadow-md transition-shadow">
            <div className="flex justify-between items-start mb-2">
              <h3 className="font-semibold">{snippet.title}</h3>
              <span className="px-2 py-1 bg-purple-100 text-purple-700 text-xs rounded">{snippet.category}</span>
            </div>
            {snippet.description && <p className="text-sm text-gray-600 mb-2">{snippet.description}</p>}
            <pre className="bg-gray-50 p-2 rounded text-xs overflow-x-auto">
              <code>{snippet.body}</code>
            </pre>
            <div className="mt-2 flex gap-2">
              {snippet.source && (
                <span className="text-xs text-gray-500">{snippet.source}</span>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );

  return (
    <div className="h-full flex flex-col bg-white">
      <div className="border-b border-gray-200 bg-gray-50">
        <div className="flex items-center gap-2 p-4">
          {[
            { id: 'metrics', label: 'Metrics', icon: BarChart3 },
            { id: 'patterns', label: 'Patterns', icon: BookOpen },
            { id: 'experiments', label: 'Experiments', icon: Flask },
            { id: 'snippets', label: 'Snippets', icon: Code2 },
          ].map((tab) => {
            const Icon = tab.icon;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id as any)}
                className={`flex items-center gap-2 px-4 py-2 rounded-md transition-colors ${
                  activeTab === tab.id
                    ? 'bg-blue-500 text-white'
                    : 'bg-white text-gray-700 hover:bg-gray-100'
                }`}
              >
                <Icon className="w-4 h-4" />
                {tab.label}
              </button>
            );
          })}
        </div>
      </div>

      <div className="flex-1 overflow-auto">
        {activeTab === 'metrics' && renderMetrics()}
        {activeTab === 'patterns' && renderPatterns()}
        {activeTab === 'experiments' && renderExperiments()}
        {activeTab === 'snippets' && renderSnippets()}
      </div>
    </div>
  );
};

const MetricCard: React.FC<{ title: string; value: number | string }> = ({ title, value }) => (
  <div className="bg-white border rounded-lg p-4 shadow-sm">
    <div className="text-sm text-gray-600 mb-1">{title}</div>
    <div className="text-2xl font-bold text-gray-900">{value}</div>
  </div>
);

const StatusBadge: React.FC<{ status: string }> = ({ status }) => {
  const colors: Record<string, string> = {
    planned: 'bg-gray-100 text-gray-700',
    in_progress: 'bg-blue-100 text-blue-700',
    successful: 'bg-green-100 text-green-700',
    partially_successful: 'bg-yellow-100 text-yellow-700',
    failed: 'bg-red-100 text-red-700',
    unclear: 'bg-purple-100 text-purple-700',
  };
  return (
    <span className={`px-2 py-1 text-xs rounded ${colors[status] || colors.planned}`}>
      {status.replace('_', ' ')}
    </span>
  );
};
