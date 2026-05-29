export interface FileInfo {
  name: string;
  path: string;
  is_directory: boolean;
  size?: number;
  modified?: string;
  extension?: string;
}

export interface FileListResponse {
  directory: string;
  files: FileInfo[];
}

export interface FileReadResponse {
  path: string;
  content: string;
  size: number;
  modified: string;
}

export interface FileSaveResponse {
  path: string;
  size: number;
  message: string;
}

export interface FileCreateResponse {
  path: string;
  type: 'file' | 'directory';
  message: string;
}

export interface FileRenameResponse {
  old_path: string;
  new_path: string;
  message: string;
}

export interface FileDeleteResponse {
  path: string;
  message: string;
}

export interface ModelElement {
  type: string;
  name: string | null;
  id: string | null;
  line: number | null;
}

export interface ModelOutlineNode {
  type: string;
  name: string | null;
  id: string | null;
  line: number | null;
  children: ModelOutlineNode[];
}

export interface GraphNode {
  id: string;
  label: string;
  type: string;
  group: string | null;
}

export interface GraphEdge {
  source: string;
  target: string;
  label: string | null;
  type: string;
}

export interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}

export interface Diagnostic {
  severity: 'error' | 'warning' | 'info';
  message: string;
  line: number | null;
  column: number | null;
  source: string;
}

export interface TranslateResponse {
  success: boolean;
  elements: ModelElement[];
  outline: ModelOutlineNode[];
  graph: GraphData | null;
  mermaid: string | null;
  raw_json: {
    elements: any[];
    outline: any[];
  };
  diagnostics: Diagnostic[];
}

export interface DiagnosticsResponse {
  diagnostics: Diagnostic[];
  error_count: number;
  warning_count: number;
  info_count: number;
}

export interface ExampleAvailableResponse {
  available: boolean;
  message: string;
}

export interface ExampleReadResponse {
  path: string;
  content: string;
  type: 'sysml' | 'kerml';
}

export interface ExampleCopyResponse {
  dest_path: string;
  message: string;
}
