# Frontend Setup Guide

## Quick Start

The React frontend has been implemented! Here's how to launch it:

### Step 1: Install Node.js (if not already installed)

```bash
# Install Node.js 20.x on WSL/Ubuntu
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs

# Verify installation
node --version  # Should show v20.x.x
npm --version   # Should show 10.x.x
```

### Step 2: Install Frontend Dependencies

```bash
cd /home/wsl-user/projects/sysmlv2-sandbox/apps/web
npm install
```

This will install:
- React 18
- TypeScript
- Vite
- Monaco Editor
- React Flow
- Axios
- Tailwind CSS
- All other dependencies

### Step 3: Start the Backend Server

In one terminal window:

```bash
cd /home/wsl-user/projects/sysmlv2-sandbox/apps/server
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

### Step 4: Start the Frontend Dev Server

In another terminal window:

```bash
cd /home/wsl-user/projects/sysmlv2-sandbox/apps/web
npm run dev
```

You should see:
```
  VITE v5.x.x  ready in XXX ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

### Step 5: Open in Browser

Open your browser and navigate to:

**http://localhost:5173**

You should see the SysML v2 Sandbox application with:
- Left panel: File Explorer
- Center panel: Monaco Editor
- Right panel: Model Viewer
- Top bar: "Browse Examples" button

## What You Can Do

### 1. Open and Edit Files
- Click on `hello.sysml` in the file explorer
- Edit the SysML code in the Monaco editor
- Save with Ctrl+S or the Save button

### 2. Validate and View Models
- Click the "Validate" button to parse your SysML code
- Switch between tabs in the Model Viewer:
  - **Outline**: Tree view of packages, parts, requirements
  - **Graph**: Visual graph of model elements
  - **Diagnostics**: Errors and warnings
  - **JSON**: Raw parsed data

### 3. Browse Examples
- Click "Browse Examples" in the top bar
- Browse SysML examples, KerML examples, or library files
- Click the copy icon to copy an example to your workspace
- Open the copied file to explore

### 4. Create New Files
- Click the "+" icon in the file explorer
- Enter a filename (e.g., `mymodel.sysml`)
- Start modeling!

## Application Features

### Monaco Editor
- Syntax highlighting for SysML v2 keywords
- Line numbers
- Minimap
- Bracket matching
- Auto-completion
- Ctrl+S to save

### Model Viewer
- **Outline View**: Hierarchical tree of model elements with line numbers
- **Graph View**: Interactive visualization with pan, zoom, and minimap
- **Diagnostics View**: Errors/warnings grouped by severity
- **JSON View**: Raw parsed model data

### File Explorer
- Tree view of workspace files
- Create files and folders
- Delete files (with confirmation)
- Context menu (right-click)
- Automatic file type icons (.sysml vs .kerml)

### Example Browser
- Search functionality
- Three tabs: SysML Examples, KerML Examples, Library Files
- One-click copy to workspace
- File size display

## Troubleshooting

### Port 5173 already in use

If you see "Port 5173 is in use", either:
- Stop the existing process using that port
- Or change the port in `vite.config.ts`:
  ```typescript
  server: {
    port: 5174,  // Use different port
    ...
  }
  ```

### Backend connection errors

If the frontend can't connect to the backend:
1. Verify backend is running on port 8000
2. Check `http://localhost:8000/health` in your browser
3. Look for CORS errors in browser console

### npm install fails

If `npm install` fails:
```bash
# Clear npm cache
npm cache clean --force

# Try again
npm install
```

### Monaco Editor not loading

Clear browser cache and hard reload (Ctrl+Shift+R).

## Next Steps

Once the frontend is running, you can:

1. **Explore Examples**: Browse and copy examples from SysML-v2-Release
2. **Create Models**: Write your own SysML v2 models
3. **Visualize**: See your models as graphs and outlines
4. **Experiment**: Learn SysML v2 syntax and patterns

## Architecture

The frontend is a single-page React application that:
- Connects to the FastAPI backend via REST API
- Uses Monaco Editor (same as VS Code) for editing
- Parses SysML using the lightweight parser in the backend
- Visualizes models using React Flow
- Proxies all API requests through Vite dev server

## Phase 2 Complete! 🎉

The frontend is now fully implemented with:
- ✅ File management
- ✅ Monaco editor with SysML highlighting
- ✅ Model visualization (outline + graph)
- ✅ Diagnostics panel
- ✅ Example browser
- ✅ Clean, professional UI

Enjoy your SysML v2 sandbox!
