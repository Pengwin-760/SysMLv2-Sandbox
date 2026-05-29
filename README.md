# SysML v2 Sandbox with Evaluation Lab

A local development environment for learning, testing, and experimenting with SysML v2 textual notation. Now includes an **Evaluation Lab** for tracking metrics, documenting patterns, managing experiments, and building a snippet library.

🌐 **GitHub**: https://github.com/Pengwin-760/SysMLv2-Sandbox

## Overview

This sandbox provides:

### Core Features
- **SysML v2 Text Editor**: Monaco editor with syntax highlighting for `.sysml` and `.kerml` files
- **File Manager**: Organize models in a local workspace
- **Model Viewer**: Visualize structure with outlines and interactive graphs
- **Example Browser**: Browse and import examples from SysML-v2-Release
- **Diagnostics**: Real-time syntax checking and warnings
- **Validation**: Parse and translate SysML v2 text (lightweight MVP parser)

### Evaluation Lab Features ✨ NEW
- **Session Metrics**: Track files opened, saved, parse attempts, and success rates
- **Pattern Notebook**: Document SysML patterns you discover with notes on what worked and what was confusing
- **Experiment Tracker**: Plan and track modeling experiments with goals, results, and follow-ups
- **Snippet Library**: Reusable SysML v2 templates with placeholder support
- **Workspace Analytics**: Summary of packages, parts, requirements, and approximate complexity
- **Event Logging**: Automatic tracking of modeling activities

## Architecture

**Backend**: Python 3.11+ with FastAPI + SQLite  
**Frontend**: React 18 + TypeScript + Vite  
**Editor**: Monaco Editor (VS Code's editor)  
**Visualization**: React Flow for graphs  
**Database**: SQLite for Evaluation Lab data

**Important**: This uses normal SysML v2 textual notation. Python is for the backend only—no Python-based SysML DSL.

## Prerequisites

- **Python 3.11+**
- **Node.js 18+** and **npm**
- **Git**
- **WSL** (if running on Windows)
- **GitHub CLI** (optional, for pushing to GitHub): `gh`

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Pengwin-760/SysMLv2-Sandbox.git
cd SysMLv2-Sandbox
```

### 2. Set Up Python Backend

```bash
cd apps/server

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Set Up Frontend

```bash
cd apps/web

# Install dependencies
npm install
```

### 4. Verify SysML-v2-Release

The official SysML v2 repository should be in `external/SysML-v2-Release`. If missing:

```bash
cd external
git clone https://github.com/Systems-Modeling/SysML-v2-Release.git
```

## Running the Application

### Start Backend

```bash
cd apps/server
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Or use the convenience script:

```bash
./start_backend.sh
```

**API Available At:**
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### Start Frontend

In a new terminal:

```bash
cd apps/web
npm run dev
```

Or use the convenience script:

```bash
./start_frontend.sh
```

**Web App Available At:** http://localhost:5173

## Features Guide

### Editor Workflow

1. **Open File**: Click a `.sysml` file in the file explorer
2. **Edit**: Write SysML v2 code with syntax highlighting
3. **Save**: Click Save or press Ctrl+S
4. **Validate**: Click Validate to parse and analyze
5. **View Results**: See outline, graph, and diagnostics in the right panel

### Example Browser

1. Click **"Browse Examples"** in the header
2. Choose tab: SysML Examples, KerML Examples, or Library Files
3. Search for specific examples
4. Click the copy icon to add to your workspace
5. Open the copied file to explore

### Evaluation Lab 🧪

1. Click **"Evaluation Lab"** button in the header
2. Switch between tabs:

**Metrics Tab:**
- View session activity (files opened/saved, parses, diagnostics)
- See workspace summary (packages, parts, requirements)
- Check clean parse ratio (your success rate)

**Patterns Tab:**
- Document SysML patterns you discover
- Note what worked and what was confusing
- Link patterns to `.sysml` files
- Save reusable snippets

**Experiments Tab:**
- Create modeling experiments with goals
- Track status: planned → in progress → successful/failed
- Document what worked and issues found
- Plan next steps

**Snippets Tab:**
- Browse reusable SysML v2 templates
- See placeholders like `{{packageName}}`
- Copy snippets to use in your models
- Create custom snippets (API-based, UI coming soon)

## Project Structure

```
sysmlv2-sandbox/
├── README.md
├── .gitignore                  # Git ignore rules
├── start_backend.sh            # Backend start script
├── start_frontend.sh           # Frontend start script
├── sysmlv2_lab.db             # SQLite database (created on first run)
├── apps/
│   ├── server/                # Python FastAPI backend
│   │   ├── app/
│   │   │   ├── api/           # REST API endpoints
│   │   │   ├── services/      # Business logic
│   │   │   ├── models/        # Pydantic models
│   │   │   ├── parser/        # Lightweight SysML parser
│   │   │   ├── db/            # Database schema and utilities
│   │   │   └── core/          # Configuration & logging
│   │   └── requirements.txt
│   └── web/                   # React TypeScript frontend
│       ├── src/
│       │   ├── components/    # UI components
│       │   ├── api/           # API clients
│       │   ├── hooks/         # Custom React hooks
│       │   └── types/         # TypeScript types
│       └── package.json
├── workspace/
│   ├── user/                  # Your SysML files
│   └── examples/              # Copied examples
├── external/
│   └── SysML-v2-Release/      # Official SysML v2 repo
├── docs/
│   ├── EVALUATION_LAB.md      # Evaluation Lab guide
│   ├── GITHUB_WORKFLOW.md     # Git/GitHub instructions
│   ├── architecture.md
│   └── roadmap.md
└── scripts/
    ├── git-status.sh          # Check Git status
    ├── git-save.sh            # Quick commit & push
    └── git-first-push.sh      # First-time GitHub push
```

## API Endpoints

### Files
- `GET /files/list` - List workspace files
- `POST /files/read` - Read file content
- `POST /files/save` - Save file
- `POST /files/create` - Create file or directory
- `POST /files/rename` - Rename file/directory
- `POST /files/delete` - Delete file/directory

### Examples
- `GET /examples/available` - Check if SysML-v2-Release is available
- `GET /examples/list` - List examples
- `POST /examples/read` - Read example file
- `POST /examples/copy` - Copy example to workspace

### Translation
- `POST /translate/parse` - Parse SysML content
- `POST /translate/diagnose` - Run diagnostics

### Evaluation Lab
- `POST /api/lab/events` - Log event
- `GET /api/lab/metrics/session` - Get session metrics
- `GET /api/lab/metrics/workspace` - Get workspace metrics
- `GET /api/lab/patterns` - List patterns
- `POST /api/lab/patterns` - Create pattern
- `GET /api/lab/experiments` - List experiments
- `POST /api/lab/experiments` - Create experiment
- `GET /api/lab/snippets` - List snippets
- `POST /api/lab/snippets/render` - Render snippet

## Testing

```bash
cd apps/server
source .venv/bin/activate
pytest
```

## GitHub Workflow

### First Time Setup

1. Authenticate with GitHub:
```bash
gh auth login
```

2. Make your first push:
```bash
./scripts/git-first-push.sh
```

### Daily Workflow

Check status:
```bash
./scripts/git-status.sh
```

Commit and push changes:
```bash
./scripts/git-save.sh "Your commit message"
```

See full guide: [docs/GITHUB_WORKFLOW.md](docs/GITHUB_WORKFLOW.md)

## Development

### Backend Development

The backend uses:
- **FastAPI** for REST API
- **Pydantic** for data validation
- **SQLite** for Evaluation Lab data
- **pathlib** for file operations
- **pytest** for testing

### Frontend Development

The frontend uses:
- **React 18** with hooks
- **TypeScript** for type safety
- **Vite** for dev server and build
- **Tailwind CSS** for styling
- **Monaco Editor** for code editing
- **React Flow** for graph visualization

### Lightweight Parser

The current parser (`lightweight_sysml_parser.py`) extracts:
- Packages, imports
- Part definitions and parts
- Requirements
- Attributes, actions, ports
- Connections

**⚠️ Important**: This is a lightweight MVP parser for visualization. It does NOT provide full SysML v2 semantic validation. Use official SysML v2 tooling for production models.

## Known Limitations

- **Parser**: Lightweight regex-based, not full SysML v2 semantics
- **Validation**: Basic syntax checking only
- **Metrics**: Approximate, based on lightweight parser
- **No Official Tooling**: Future integration planned
- **Local Only**: No cloud sync or team collaboration
- **Single User**: No authentication or multi-user support

## Roadmap

### Phase 1 (✅ Complete)
- Project structure
- Python backend with FastAPI
- File management API
- Lightweight SysML parser
- Example browser API
- Translation/diagnostics API
- Basic tests

### Phase 2 (✅ Complete)
- React frontend
- Monaco editor integration
- Model viewer (Mermaid/React Flow)
- File tree browser
- Diagnostics panel

### Phase 3 (✅ Complete)
- Git/GitHub integration
- Evaluation Lab features:
  - Session metrics
  - Pattern notebook
  - Experiment tracker
  - Snippet library
  - Workspace analytics
  - Event logging

### Phase 4 (Future)
- Official SysML v2 Pilot Implementation integration
- SysML v2 API Services integration
- Simulation capabilities
- Requirements traceability
- Advanced graph visualization
- Snippet UI enhancements (render forms, edit)
- Export patterns/experiments as reports
- Import/export snippet libraries

## Resources

- **SysML v2 Release**: https://github.com/Systems-Modeling/SysML-v2-Release
- **SysML v2 Specification**: https://www.omg.org/spec/SysML/
- **Pilot Implementation**: https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation

## Contributing

This is a personal learning sandbox. Feel free to fork and adapt for your own use.

## Documentation

- [Evaluation Lab Guide](docs/EVALUATION_LAB.md) - Detailed lab features
- [GitHub Workflow](docs/GITHUB_WORKFLOW.md) - Git/GitHub instructions
- [Architecture](docs/architecture.md) - Technical design
- [Roadmap](docs/roadmap.md) - Future plans

## License

Educational/personal use. See individual dependencies for their licenses.

## Support

For issues or questions about the sandbox:
- Check the documentation in `docs/`
- Review API docs at http://localhost:8000/docs
- Check GitHub issues (if enabled)

For SysML v2 language questions:
- Refer to official SysML v2 specification
- Check SysML-v2-Release examples
- Consult SysML v2 community resources

---

**Happy Modeling!** 🚀 Explore SysML v2, document your patterns, track your experiments, and build your snippet library.
