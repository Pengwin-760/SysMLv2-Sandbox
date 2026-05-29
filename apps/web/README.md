# SysML v2 Sandbox - Web Frontend

React-based web interface for the SysML v2 Sandbox.

## Prerequisites

- **Node.js 18+** and **npm**
- Backend server running at `http://localhost:8000`

## Installation

```bash
# Install Node.js if not already installed (WSL/Ubuntu)
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs

# Verify installation
node --version
npm --version

# Install dependencies
cd apps/web
npm install
```

## Running the Application

### 1. Start the Backend

In one terminal:

```bash
cd apps/server
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Start the Frontend

In another terminal:

```bash
cd apps/web
npm run dev
```

The application will be available at: **http://localhost:5173**

## Features

### File Explorer
- Browse workspace files and folders
- Create new `.sysml` and `.kerml` files
- Create folders
- Delete files/folders
- Context menu for file operations

### SysML Editor
- Monaco editor with SysML syntax highlighting
- Auto-save indicator (dirty state)
- Save with Ctrl+S
- Validate button to parse and analyze model

### Model Viewer
- **Outline Tab**: Hierarchical tree view of model elements
- **Graph Tab**: Interactive graph visualization with React Flow
- **Diagnostics Tab**: Errors, warnings, and info messages
- **JSON Tab**: Raw parsed model data

### Example Browser
- Browse SysML examples from official SysML-v2-Release repo
- Browse KerML examples
- Browse library files
- Search examples
- Copy examples to workspace with one click

## Development

### Project Structure

```
src/
├── api/              # API client layer
├── components/
│   ├── Editor/       # Monaco editor components
│   ├── FileExplorer/ # File tree and explorer
│   ├── ModelViewer/  # Model visualization tabs
│   └── ExampleBrowser/ # Example browsing modal
├── hooks/            # Custom React hooks
├── types/            # TypeScript type definitions
├── styles/           # Global CSS
├── App.tsx           # Main application component
└── main.tsx          # Entry point
```

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

### API Proxy

The Vite dev server proxies API requests to `http://localhost:8000`:
- `/files/*` - File operations
- `/examples/*` - Example browsing
- `/translate/*` - SysML parsing and translation

## Keyboard Shortcuts

- **Ctrl+S** - Save current file
- **Ctrl+N** - New file (via file explorer)

## Browser Support

- Chrome/Edge (recommended)
- Firefox
- Safari

## Troubleshooting

### Backend not connected

If you see "Backend not connected" errors:
1. Make sure the backend server is running on port 8000
2. Check that CORS is properly configured in the backend
3. Verify the proxy configuration in `vite.config.ts`

### Monaco Editor not loading

Clear browser cache and reload the page. Monaco Editor is loaded from CDN.

### React Flow graph not displaying

Make sure the SysML file has been parsed (click Validate button) and contains model elements.

## Technology Stack

- **React 18** - UI framework
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **Monaco Editor** - Code editor (VS Code's editor)
- **React Flow** - Graph visualization
- **Axios** - HTTP client
- **Tailwind CSS** - Styling
- **Lucide React** - Icons

## Known Limitations

- No multi-file tabs (single file at a time)
- No split editor view
- Basic graph layout (may need tuning for complex models)
- No collaborative editing
- Desktop-first design (limited mobile support)

## Future Enhancements

- Multiple file tabs
- Split editor view
- Advanced graph layout algorithms
- Dark theme
- Settings persistence
- Export functionality
- Git integration
- Real-time collaboration

## License

See project root for license information.
