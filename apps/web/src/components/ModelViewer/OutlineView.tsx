import { useState } from 'react';
import { ChevronRight, ChevronDown } from 'lucide-react';
import type { ModelOutlineNode } from '../../types/api';

interface OutlineViewProps {
  outline: ModelOutlineNode[];
  onLineClick?: (line: number) => void;
}

export const OutlineView: React.FC<OutlineViewProps> = ({ outline, onLineClick }) => {
  const [expanded, setExpanded] = useState<Set<string>>(new Set());

  const toggleExpand = (key: string) => {
    setExpanded((prev) => {
      const next = new Set(prev);
      if (next.has(key)) {
        next.delete(key);
      } else {
        next.add(key);
      }
      return next;
    });
  };

  const renderNode = (node: ModelOutlineNode, depth: number = 0, index: number = 0) => {
    const key = `${node.type}-${node.name}-${node.line}-${index}`;
    const hasChildren = node.children && node.children.length > 0;
    const isExpanded = expanded.has(key);

    const getTypeColor = (type: string) => {
      switch (type) {
        case 'package':
          return 'text-blue-600';
        case 'part_def':
        case 'part':
          return 'text-orange-600';
        case 'requirement':
        case 'requirement_def':
          return 'text-green-600';
        case 'action':
        case 'action_def':
          return 'text-purple-600';
        case 'attribute':
          return 'text-gray-600';
        default:
          return 'text-gray-700';
      }
    };

    return (
      <div key={key}>
        <div
          className="flex items-center gap-1 px-2 py-1 hover:bg-gray-50 cursor-pointer"
          style={{ paddingLeft: `${depth * 16 + 8}px` }}
          onClick={() => {
            if (hasChildren) toggleExpand(key);
            if (node.line && onLineClick) onLineClick(node.line);
          }}
        >
          {hasChildren ? (
            <span className="w-4 h-4 flex items-center justify-center">
              {isExpanded ? (
                <ChevronDown className="w-3 h-3" />
              ) : (
                <ChevronRight className="w-3 h-3" />
              )}
            </span>
          ) : (
            <span className="w-4" />
          )}
          <span className={`text-xs font-semibold ${getTypeColor(node.type)}`}>
            {node.type}
          </span>
          {node.name && <span className="text-sm">{node.name}</span>}
          {node.id && <span className="text-xs text-gray-400">#{node.id}</span>}
          {node.line && <span className="text-xs text-gray-400 ml-auto">:{node.line}</span>}
        </div>
        {hasChildren && isExpanded && (
          <div>
            {node.children.map((child, i) => renderNode(child, depth + 1, i))}
          </div>
        )}
      </div>
    );
  };

  if (!outline || outline.length === 0) {
    return (
      <div className="flex items-center justify-center h-full text-gray-500 text-sm">
        No outline available
      </div>
    );
  }

  return <div className="overflow-auto h-full">{outline.map((node, i) => renderNode(node, 0, i))}</div>;
};
