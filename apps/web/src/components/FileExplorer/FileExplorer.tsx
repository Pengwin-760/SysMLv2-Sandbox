import { useEffect, useState } from 'react';
import { Plus, FolderPlus, RefreshCw } from 'lucide-react';
import { FileTree } from './FileTree';
import type { FileInfo } from '../../types/api';

interface FileExplorerProps {
  files: FileInfo[];
  onFileSelect: (path: string) => void;
  onRefresh: () => void;
  onCreateFile: () => void;
  onCreateFolder: () => void;
  onDelete: (path: string) => void;
  selectedPath: string | null;
  loading: boolean;
}

export const FileExplorer: React.FC<FileExplorerProps> = ({
  files,
  onFileSelect,
  onRefresh,
  onCreateFile,
  onCreateFolder,
  onDelete,
  selectedPath,
  loading,
}) => {
  const [contextMenu, setContextMenu] = useState<{
    x: number;
    y: number;
    file: FileInfo;
  } | null>(null);

  const handleContextMenu = (event: React.MouseEvent, file: FileInfo) => {
    event.preventDefault();
    setContextMenu({ x: event.clientX, y: event.clientY, file });
  };

  const closeContextMenu = () => {
    setContextMenu(null);
  };

  useEffect(() => {
    const handleClick = () => closeContextMenu();
    document.addEventListener('click', handleClick);
    return () => document.removeEventListener('click', handleClick);
  }, []);

  return (
    <div className="flex flex-col h-full bg-gray-50 border-r border-gray-200">
      <div className="flex items-center justify-between px-3 py-2 border-b border-gray-200 bg-white">
        <h2 className="text-sm font-semibold text-gray-700">Workspace</h2>
        <div className="flex gap-1">
          <button
            onClick={onCreateFile}
            className="p-1 hover:bg-gray-100 rounded"
            title="New File"
          >
            <Plus className="w-4 h-4 text-gray-600" />
          </button>
          <button
            onClick={onCreateFolder}
            className="p-1 hover:bg-gray-100 rounded"
            title="New Folder"
          >
            <FolderPlus className="w-4 h-4 text-gray-600" />
          </button>
          <button
            onClick={onRefresh}
            className="p-1 hover:bg-gray-100 rounded"
            title="Refresh"
            disabled={loading}
          >
            <RefreshCw className={`w-4 h-4 text-gray-600 ${loading ? 'animate-spin' : ''}`} />
          </button>
        </div>
      </div>

      <div className="flex-1 overflow-auto">
        {loading && files.length === 0 ? (
          <div className="flex items-center justify-center h-full text-gray-500 text-sm">
            Loading...
          </div>
        ) : files.length === 0 ? (
          <div className="flex items-center justify-center h-full text-gray-500 text-sm">
            No files found
          </div>
        ) : (
          <FileTree
            files={files}
            onFileSelect={onFileSelect}
            onContextMenu={handleContextMenu}
            selectedPath={selectedPath}
          />
        )}
      </div>

      {contextMenu && (
        <div
          className="fixed bg-white shadow-lg border border-gray-200 rounded-md py-1 z-50"
          style={{ left: contextMenu.x, top: contextMenu.y }}
        >
          {!contextMenu.file.is_directory && (
            <button
              className="w-full px-4 py-2 text-left text-sm hover:bg-gray-100"
              onClick={() => {
                onFileSelect(contextMenu.file.path);
                closeContextMenu();
              }}
            >
              Open
            </button>
          )}
          <button
            className="w-full px-4 py-2 text-left text-sm hover:bg-gray-100 text-red-600"
            onClick={() => {
              onDelete(contextMenu.file.path);
              closeContextMenu();
            }}
          >
            Delete
          </button>
        </div>
      )}
    </div>
  );
};
