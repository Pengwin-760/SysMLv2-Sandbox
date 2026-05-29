import { useState } from 'react';
import { FileTreeNode } from './FileTreeNode';
import type { FileInfo } from '../../types/api';

interface FileTreeProps {
  files: FileInfo[];
  onFileSelect: (path: string) => void;
  onContextMenu: (event: React.MouseEvent, file: FileInfo) => void;
  selectedPath: string | null;
}

export const FileTree: React.FC<FileTreeProps> = ({
  files,
  onFileSelect,
  onContextMenu,
  selectedPath,
}) => {
  const [expandedFolders, setExpandedFolders] = useState<Set<string>>(new Set());

  const toggleFolder = (path: string) => {
    setExpandedFolders((prev) => {
      const next = new Set(prev);
      if (next.has(path)) {
        next.delete(path);
      } else {
        next.add(path);
      }
      return next;
    });
  };

  const renderTree = (items: FileInfo[], depth: number = 0) => {
    const sortedItems = [...items].sort((a, b) => {
      if (a.is_directory && !b.is_directory) return -1;
      if (!a.is_directory && b.is_directory) return 1;
      return a.name.localeCompare(b.name);
    });

    return sortedItems.map((item) => {
      const expanded = expandedFolders.has(item.path);
      return (
        <div key={item.path}>
          <FileTreeNode
            file={item}
            depth={depth}
            expanded={expanded}
            onToggle={() => toggleFolder(item.path)}
            onSelect={onFileSelect}
            onContextMenu={onContextMenu}
            selected={selectedPath === item.path}
          />
        </div>
      );
    });
  };

  return <div className="overflow-auto">{renderTree(files)}</div>;
};
