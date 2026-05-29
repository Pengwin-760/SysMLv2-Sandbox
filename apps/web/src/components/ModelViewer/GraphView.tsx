import { useCallback } from 'react';
import {
  ReactFlow,
  Node,
  Edge,
  Background,
  Controls,
  MiniMap,
  useNodesState,
  useEdgesState,
  MarkerType,
} from '@xyflow/react';
import '@xyflow/react/dist/style.css';
import type { GraphData } from '../../types/api';

interface GraphViewProps {
  graphData: GraphData | null;
}

export const GraphView: React.FC<GraphViewProps> = ({ graphData }) => {
  const getNodeColor = (type: string) => {
    switch (type) {
      case 'package':
        return '#e1f5ff';
      case 'part_def':
      case 'part':
        return '#fff4e1';
      case 'requirement':
      case 'requirement_def':
        return '#f4ffe1';
      case 'action':
      case 'action_def':
        return '#ffe1f5';
      default:
        return '#f0f0f0';
    }
  };

  const createNodes = (graphData: GraphData): Node[] => {
    return graphData.nodes.map((node, index) => ({
      id: node.id,
      data: { label: node.label },
      position: { x: (index % 3) * 200, y: Math.floor(index / 3) * 100 },
      style: {
        background: getNodeColor(node.type),
        border: '1px solid #333',
        borderRadius: 8,
        padding: 10,
        fontSize: 12,
      },
    }));
  };

  const createEdges = (graphData: GraphData): Edge[] => {
    return graphData.edges.map((edge, index) => ({
      id: `e${index}`,
      source: edge.source,
      target: edge.target,
      label: edge.label || undefined,
      markerEnd: {
        type: MarkerType.ArrowClosed,
      },
      style: { stroke: '#666' },
    }));
  };

  const initialNodes = graphData ? createNodes(graphData) : [];
  const initialEdges = graphData ? createEdges(graphData) : [];

  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);

  if (!graphData || graphData.nodes.length === 0) {
    return (
      <div className="flex items-center justify-center h-full text-gray-500 text-sm">
        No graph data available
      </div>
    );
  }

  return (
    <div className="h-full w-full">
      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        fitView
      >
        <Background />
        <Controls />
        <MiniMap />
      </ReactFlow>
    </div>
  );
};
