import { useEffect, useState } from 'react';
import { BookOpen, FlaskConical } from 'lucide-react';
import { FileExplorer } from './components/FileExplorer/FileExplorer';
import { SysMLEditor } from './components/Editor/SysMLEditor';
import { EditorToolbar } from './components/Editor/EditorToolbar';
import { ModelViewer } from './components/ModelViewer/ModelViewer';
import { ExampleBrowser } from './components/ExampleBrowser/ExampleBrowser';
import { EvaluationLab } from './components/EvaluationLab/EvaluationLab';
import { useFileManager } from './hooks/useFileManager';
import { useTranslate } from './hooks/useTranslate';
import { labApi } from './api/lab';

function App() {
  const {
    files,
    currentFile,
    loading: fileLoading,
    error,
    loadFiles,
    openFile,
    saveFile,
    createFile,
    createFolder,
    deleteFile,
    updateCurrentFileContent,
    closeFile,
  } = useFileManager();

  const { translateResult, loading: translateLoading, manualParse } = useTranslate(
    currentFile?.content || null
  );

  const [exampleBrowserOpen, setExampleBrowserOpen] = useState(false);
  const [viewMode, setViewMode] = useState<'editor' | 'lab'>('editor');

  useEffect(() => {
    loadFiles();
  }, [loadFiles]);

  useEffect(() => {
    const autoOpenFirst = async () => {
      if (files.length > 0 && !currentFile) {
        const firstSysmlFile = files.find(
          (f) => !f.is_directory && f.extension === '.sysml'
        );
        if (firstSysmlFile) {
          await openFile(firstSysmlFile.path);
        }
      }
    };
    autoOpenFirst();
  }, [files, currentFile, openFile]);

  const handleSave = async () => {
    if (currentFile && currentFile.isDirty) {
      await saveFile(currentFile.path, currentFile.content);
      // Log event
      labApi.logEvent({ event_type: 'file_saved', file_path: currentFile.path }).catch(console.error);
    }
  };

  const handleCreateFile = () => {
    const name = prompt('Enter file name (e.g., model.sysml):');
    if (name) {
      createFile(name, '');
    }
  };

  const handleCreateFolder = () => {
    const name = prompt('Enter folder name:');
    if (name) {
      createFolder(name);
    }
  };

  const handleDelete = (path: string) => {
    if (confirm(`Are you sure you want to delete ${path}?`)) {
      deleteFile(path);
    }
  };

  const handleCopyExample = async (
    sourcePath: string,
    destPath: string,
    sourceType: 'example' | 'library'
  ) => {
    const { examplesApi } = await import('./api/examples');
    try {
      await examplesApi.copy(sourcePath, destPath, sourceType);
      alert(`Copied ${destPath} to workspace`);
      await loadFiles();
      setExampleBrowserOpen(false);
    } catch (err: any) {
      alert(`Failed to copy: ${err.message}`);
    }
  };

  return (
    <div className="flex flex-col h-screen">
      <header className="flex items-center justify-between px-4 py-3 bg-gradient-to-r from-blue-600 to-blue-700 text-white shadow-md">
        <h1 className="text-xl font-bold">SysML v2 Sandbox</h1>
        <div className="flex gap-2">
          <button
            onClick={() => setViewMode(viewMode === 'editor' ? 'lab' : 'editor')}
            className="flex items-center gap-2 px-4 py-2 bg-white text-blue-600 rounded-md hover:bg-blue-50 transition-colors"
          >
            <FlaskConical className="w-4 h-4" />
            {viewMode === 'editor' ? 'Evaluation Lab' : 'Back to Editor'}
          </button>
          {viewMode === 'editor' && (
            <button
              onClick={() => setExampleBrowserOpen(true)}
              className="flex items-center gap-2 px-4 py-2 bg-white text-blue-600 rounded-md hover:bg-blue-50 transition-colors"
            >
              <BookOpen className="w-4 h-4" />
              Browse Examples
            </button>
          )}
        </div>
      </header>

      {error && (
        <div className="px-4 py-2 bg-red-100 text-red-700 text-sm border-b border-red-200">
          {error}
        </div>
      )}

      {viewMode === 'lab' ? (
        <div className="flex-1 overflow-hidden">
          <EvaluationLab />
        </div>
      ) : (
      <div className="flex flex-1 overflow-hidden">
        <div className="w-64 flex-shrink-0">
          <FileExplorer
            files={files}
            onFileSelect={openFile}
            onRefresh={loadFiles}
            onCreateFile={handleCreateFile}
            onCreateFolder={handleCreateFolder}
            onDelete={handleDelete}
            selectedPath={currentFile?.path || null}
            loading={fileLoading}
          />
        </div>

        <div className="flex-1 flex flex-col">
          <EditorToolbar
            filePath={currentFile?.path || null}
            isDirty={currentFile?.isDirty || false}
            onSave={handleSave}
            onValidate={manualParse}
            onClose={closeFile}
          />

          <div className="flex-1 overflow-hidden">
            {currentFile ? (
              <SysMLEditor
                content={currentFile.content}
                onChange={updateCurrentFileContent}
                onSave={handleSave}
                readOnly={currentFile.isReadOnly}
              />
            ) : (
              <div className="flex items-center justify-center h-full text-gray-500">
                <div className="text-center">
                  <p className="text-lg mb-2">No file open</p>
                  <p className="text-sm">Select a file from the explorer or create a new one</p>
                </div>
              </div>
            )}
          </div>
        </div>

        <div className="w-96 flex-shrink-0">
          <ModelViewer translateResult={translateResult} loading={translateLoading} />
        </div>
      </div>
      )}

      <ExampleBrowser
        isOpen={exampleBrowserOpen}
        onClose={() => setExampleBrowserOpen(false)}
        onCopyExample={handleCopyExample}
      />
    </div>
  );
}

export default App;
