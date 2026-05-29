import { ChevronRight, ChevronDown, File, Folder, FolderOpen } from 'lucide-react';
import type { FileInfo } from '../../types/api';

interface FileTreeNodeProps {
  file: FileInfo;
  depth: number;
  expanded: boolean;
  onToggle: () => void;
  onSelect: (path: string) => void;
  onContextMenu: (event: React.MouseEvent, file: FileInfo) => void;
  selected: boolean;
}

export const FileTreeNode: React.FC<FileTreeNodeProps> = ({
  file,
  depth,
  expanded,
  onToggle,
  onSelect,
  onContextMenu,
  selected,
}) => {
  const handleClick = () => {
    if (file.is_directory) {
      onToggle();
    } else {
      onSelect(file.path);
    }
  };

  const getFileIcon = () => {
    if (file.is_directory) {
      return expanded ? (
        <FolderOpen className="w-4 h-4 text-blue-500" />
      ) : (
        <Folder className="w-4 h-4 text-blue-500" />
      );
    }
    const color = file.extension === '.sysml' ? 'text-green-600' : 'text-purple-600';
    return <File className={`w-4 h-4 ${color}`} />;
  };

  return (
    <div
      className={`flex items-center gap-1 px-2 py-1 cursor-pointer hover:bg-gray-100 ${
        selected ? 'bg-blue-50' : ''
      }`}
      style={{ paddingLeft: `${depth * 16 + 8}px` }}
      onClick={handleClick}
      onContextMenu={(e) => onContextMenu(e, file)}
    >
      {file.is_directory && (
        <span className="w-4 h-4 flex items-center justify-center">
          {expanded ? (
            <ChevronDown className="w-3 h-3" />
          ) : (
            <ChevronRight className="w-3 h-3" />
          )}
        </span>
      )}
      {!file.is_directory && <span className="w-4" />}
      {getFileIcon()}
      <span className="text-sm truncate">{file.name}</span>
    </div>
  );
};
