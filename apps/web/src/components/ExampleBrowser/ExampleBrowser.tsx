import { useState, useEffect } from 'react';
import { X, Copy, FileText } from 'lucide-react';
import { useExamples } from '../../hooks/useExamples';
import type { FileInfo } from '../../types/api';

interface ExampleBrowserProps {
  isOpen: boolean;
  onClose: () => void;
  onCopyExample: (sourcePath: string, destPath: string, sourceType: 'example' | 'library') => void;
}

type ExampleTab = 'sysml' | 'kerml' | 'library';

export const ExampleBrowser: React.FC<ExampleBrowserProps> = ({
  isOpen,
  onClose,
  onCopyExample,
}) => {
  const { examples, libraryFiles, loadExamples, loadLibrary, loading } = useExamples();
  const [activeTab, setActiveTab] = useState<ExampleTab>('sysml');
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedExample, setSelectedExample] = useState<FileInfo | null>(null);

  useEffect(() => {
    if (isOpen) {
      if (activeTab === 'library') {
        loadLibrary();
      } else {
        loadExamples(activeTab);
      }
    }
  }, [isOpen, activeTab, loadExamples, loadLibrary]);

  if (!isOpen) return null;

  const currentFiles = activeTab === 'library' ? libraryFiles : examples;
  const filteredFiles = currentFiles.filter((file) =>
    file.name.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const handleCopy = (file: FileInfo) => {
    const destPath = file.name;
    const sourceType = activeTab === 'library' ? 'library' : 'example';
    onCopyExample(file.path, destPath, sourceType);
    setSelectedExample(null);
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg shadow-xl w-full max-w-4xl h-3/4 flex flex-col">
        <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200">
          <h2 className="text-xl font-semibold text-gray-800">Example Browser</h2>
          <button
            onClick={onClose}
            className="text-gray-500 hover:text-gray-700"
          >
            <X className="w-6 h-6" />
          </button>
        </div>

        <div className="flex items-center gap-2 px-6 py-3 border-b border-gray-200 bg-gray-50">
          {(['sysml', 'kerml', 'library'] as ExampleTab[]).map((tab) => (
            <button
              key={tab}
              onClick={() => {
                setActiveTab(tab);
                setSearchTerm('');
                setSelectedExample(null);
              }}
              className={`px-4 py-2 text-sm font-medium rounded-md ${
                activeTab === tab
                  ? 'bg-blue-500 text-white'
                  : 'bg-white text-gray-700 hover:bg-gray-100'
              }`}
            >
              {tab === 'sysml' && 'SysML Examples'}
              {tab === 'kerml' && 'KerML Examples'}
              {tab === 'library' && 'Library Files'}
            </button>
          ))}
        </div>

        <div className="px-6 py-3 border-b border-gray-200">
          <input
            type="text"
            placeholder="Search examples..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        <div className="flex-1 overflow-auto p-6">
          {loading ? (
            <div className="flex items-center justify-center h-full text-gray-500">
              Loading examples...
            </div>
          ) : filteredFiles.length === 0 ? (
            <div className="flex items-center justify-center h-full text-gray-500">
              No examples found
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {filteredFiles.map((file) => (
                <div
                  key={file.path}
                  className="border border-gray-200 rounded-lg p-4 hover:border-blue-500 hover:shadow-md transition-all cursor-pointer"
                  onClick={() => setSelectedExample(file)}
                >
                  <div className="flex items-start justify-between">
                    <div className="flex items-center gap-2 flex-1 min-w-0">
                      <FileText className="w-5 h-5 text-blue-500 flex-shrink-0" />
                      <div className="flex-1 min-w-0">
                        <div className="font-medium text-gray-800 truncate">{file.name}</div>
                        <div className="text-xs text-gray-500 mt-1">{file.path}</div>
                      </div>
                    </div>
                    <button
                      onClick={(e) => {
                        e.stopPropagation();
                        handleCopy(file);
                      }}
                      className="ml-2 p-2 text-blue-500 hover:bg-blue-50 rounded"
                      title="Copy to workspace"
                    >
                      <Copy className="w-4 h-4" />
                    </button>
                  </div>
                  {file.size && (
                    <div className="text-xs text-gray-400 mt-2">
                      {(file.size / 1024).toFixed(2)} KB
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
