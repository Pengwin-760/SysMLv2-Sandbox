import { useEffect, useRef } from 'react';
import Editor, { Monaco } from '@monaco-editor/react';
import { editor } from 'monaco-editor';

interface SysMLEditorProps {
  content: string;
  onChange: (value: string) => void;
  onSave: () => void;
  readOnly?: boolean;
}

export const SysMLEditor: React.FC<SysMLEditorProps> = ({
  content,
  onChange,
  onSave,
  readOnly = false,
}) => {
  const editorRef = useRef<editor.IStandaloneCodeEditor | null>(null);

  const handleEditorDidMount = (
    editorInstance: editor.IStandaloneCodeEditor,
    monaco: Monaco
  ) => {
    editorRef.current = editorInstance;

    monaco.languages.register({ id: 'sysml' });

    monaco.languages.setMonarchTokensProvider('sysml', {
      keywords: [
        'package', 'part', 'def', 'requirement', 'action', 'attribute', 'port',
        'connection', 'import', 'connect', 'bind', 'doc', 'abstract', 'about',
        'accept', 'actor', 'alias', 'all', 'allocate', 'analysis', 'assert',
        'assume', 'behavior', 'binding', 'by', 'calc', 'case', 'comment',
        'concern', 'constraint', 'decide', 'default', 'defined', 'dependency',
        'derived', 'do', 'else', 'end', 'entry', 'enum', 'event', 'exhibit',
        'exit', 'exposure', 'filter', 'first', 'flow', 'fork', 'frame', 'from',
        'hastype', 'if', 'implies', 'in', 'individual', 'inout', 'interface',
        'item', 'join', 'language', 'library', 'link', 'locale', 'loop',
        'merge', 'message', 'metadata', 'nonunique', 'not', 'null', 'objective',
        'occurrence', 'of', 'ordered', 'out', 'parallel', 'perform', 'private',
        'protected', 'public', 'readonly', 'redefines', 'ref', 'references',
        'rendering', 'rep', 'require', 'return', 'satisfy', 'send', 'snapshot',
        'specializes', 'stake', 'stakeholder', 'state', 'stream', 'subject',
        'subset', 'subsets', 'succession', 'then', 'timeslice', 'to',
        'transition', 'tributary', 'until', 'use', 'variant', 'variation',
        'verify', 'via', 'view', 'viewpoint', 'when', 'while',
      ],
      operators: ['=', ':', '::', '.', ';', ',', '{', '}', '[', ']', '(', ')'],
      tokenizer: {
        root: [
          [
            /[a-z_$][\w$]*/,
            {
              cases: {
                '@keywords': 'keyword',
                '@default': 'identifier',
              },
            },
          ],
          [/[A-Z][\w$]*/, 'type.identifier'],
          [/"([^"\\]|\\.)*$/, 'string.invalid'],
          [/"/, { token: 'string.quote', bracket: '@open', next: '@string' }],
          [/\/\*/, 'comment', '@comment'],
          [/\/\/.*$/, 'comment'],
        ],
        comment: [
          [/[^/*]+/, 'comment'],
          [/\*\//, 'comment', '@pop'],
          [/[/*]/, 'comment'],
        ],
        string: [
          [/[^\\"]+/, 'string'],
          [/"/, { token: 'string.quote', bracket: '@close', next: '@pop' }],
        ],
      },
    });

    monaco.languages.setLanguageConfiguration('sysml', {
      comments: {
        lineComment: '//',
        blockComment: ['/*', '*/'],
      },
      brackets: [
        ['{', '}'],
        ['[', ']'],
        ['(', ')'],
      ],
      autoClosingPairs: [
        { open: '{', close: '}' },
        { open: '[', close: ']' },
        { open: '(', close: ')' },
        { open: '"', close: '"' },
      ],
    });

    editorInstance.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyS, () => {
      onSave();
    });
  };

  return (
    <Editor
      height="100%"
      language="sysml"
      value={content}
      onChange={(value) => onChange(value || '')}
      onMount={handleEditorDidMount}
      options={{
        readOnly,
        minimap: { enabled: true },
        fontSize: 14,
        lineNumbers: 'on',
        renderWhitespace: 'selection',
        tabSize: 2,
        automaticLayout: true,
      }}
      theme="vs-light"
    />
  );
};
