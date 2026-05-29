import { Save, Play, X } from 'lucide-react';

interface EditorToolbarProps {
  filePath: string | null;
  isDirty: boolean;
  onSave: () => void;
  onValidate: () => void;
  onClose: () => void;
}

export const EditorToolbar: React.FC<EditorToolbarProps> = ({
  filePath,
  isDirty,
  onSave,
  onValidate,
  onClose,
}) => {
  if (!filePath) {
    return (
      <div className="flex items-center justify-between px-4 py-2 border-b border-gray-200 bg-white">
        <div className="text-sm text-gray-500">No file open</div>
      </div>
    );
  }

  return (
    <div className="flex items-center justify-between px-4 py-2 border-b border-gray-200 bg-white">
      <div className="flex items-center gap-2">
        <span className="text-sm font-mono text-gray-700">{filePath}</span>
        {isDirty && (
          <span className="w-2 h-2 bg-blue-500 rounded-full" title="Unsaved changes" />
        )}
      </div>

      <div className="flex items-center gap-2">
        <button
          onClick={onValidate}
          className="flex items-center gap-1 px-3 py-1 text-sm bg-green-500 text-white rounded hover:bg-green-600"
          title="Validate (Parse SysML)"
        >
          <Play className="w-4 h-4" />
          Validate
        </button>
        <button
          onClick={onSave}
          className={`flex items-center gap-1 px-3 py-1 text-sm rounded ${
            isDirty
              ? 'bg-blue-500 text-white hover:bg-blue-600'
              : 'bg-gray-200 text-gray-500 cursor-not-allowed'
          }`}
          disabled={!isDirty}
          title="Save (Ctrl+S)"
        >
          <Save className="w-4 h-4" />
          Save
        </button>
        <button
          onClick={onClose}
          className="flex items-center gap-1 px-2 py-1 text-sm text-gray-600 hover:bg-gray-100 rounded"
          title="Close file"
        >
          <X className="w-4 h-4" />
        </button>
      </div>
    </div>
  );
};
