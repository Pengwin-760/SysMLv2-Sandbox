export interface EditorFile {
  path: string;
  content: string;
  isDirty: boolean;
  isReadOnly: boolean;
}

export interface EditorState {
  currentFile: EditorFile | null;
  openFiles: EditorFile[];
}
