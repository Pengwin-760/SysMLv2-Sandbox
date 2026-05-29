# SysML v2 Sandbox

A local web application for writing, managing, and exploring SysML v2 textual models.

## Overview

This sandbox provides:

- **SysML v2 Text Editor**: Write and edit standard `.sysml` and `.kerml` files using Monaco editor
- **File Manager**: Organize your models in a workspace
- **Example Browser**: Browse and import examples from the official SysML-v2-Release repository
- **Model Viewer**: Visualize model structure with outlines and graphs
- **Diagnostics**: Basic syntax checking and warnings
- **Validation**: Parse and translate SysML v2 text (lightweight MVP parser)

**Important**: This is an MVP using a lightweight parser. Full semantic validation requires integration with the official SysML v2 Pilot Implementation (future enhancement).

## Prerequisites

- **Python 3.11+**
- **Node.js 18+** (for frontend)
- **Git**
- **WSL** (if running on Windows)

## Setup

### 1. Clone SysML-v2-Release Repository

The application uses the official SysML-v2-Release repository for examples and libraries:

```bash
cd /home/wsl-user/projects/sysmlv2-sandbox
# Repository should already be cloned in external/SysML-v2-Release

# To update the repository:
cd external/SysML-v2-Release
git pull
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

### 3. Set Up Frontend (when Node.js is installed)

```bash
cd apps/web

# Install dependencies
npm install
```

## Running the Application

### Start Backend Server

```bash
cd apps/server
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

### Start Frontend (when ready)

```bash
cd apps/web
npm run dev
```

The web app will be available at: http://localhost:5173

## Project Structure

```
sysmlv2-sandbox/
├── apps/
│   ├── server/          # Python FastAPI backend
│   │   ├── app/
│   │   │   ├── api/           # REST API endpoints
│   │   │   ├── services/      # Business logic
│   │   │   ├── models/        # Pydantic models
│   │   │   ├── parser/        # SysML parser
│   │   │   ├── core/          # Configuration & logging
│   │   │   └── tests/         # Pytest tests
│   │   └── requirements.txt
│   └── web/             # React frontend (TODO)
├── workspace/
│   ├── user/            # Your SysML files
│   └── examples/        # Copied examples
├── external/
│   └── SysML-v2-Release/  # Official repo (cloned)
└── docs/
```

## API Endpoints

### Files
- `GET /files/list?directory=` - List workspace files
- `POST /files/read` - Read file content
- `POST /files/save` - Save file
- `POST /files/create` - Create file or directory
- `POST /files/rename` - Rename file/directory
- `POST /files/delete` - Delete file/directory

### Examples
- `GET /examples/available` - Check if SysML-v2-Release is available
- `GET /examples/list?example_type=sysml` - List examples
- `GET /examples/library/list` - List library files
- `POST /examples/read` - Read example file
- `POST /examples/copy` - Copy example to workspace

### Translation
- `POST /translate/parse` - Parse SysML content
- `POST /translate/diagnose` - Run diagnostics

## Testing

```bash
cd apps/server
source .venv/bin/activate
pytest
```

## Development

### Backend Development

The backend uses:
- **FastAPI** for REST API
- **Pydantic** for data validation
- **pathlib** for file operations
- **pytest** for testing

### Lightweight Parser

The current parser (`lightweight_sysml_parser.py`) extracts:
- Packages
- Part definitions and parts
- Requirements
- Attributes
- Actions
- Ports
- Connections
- Imports

**TODO**: Replace with official SysML v2 Pilot Implementation for full semantic validation.

### Adding New Endpoints

1. Create models in `app/models/`
2. Create service in `app/services/`
3. Create API router in `app/api/`
4. Register router in `app/main.py`

## Known Limitations

- **Parser**: Lightweight regex-based parser, not full SysML v2 semantics
- **Validation**: Basic syntax checking only
- **No official tooling integration** (planned for future)
- **Frontend**: Not yet implemented (Phase 4)
- **Simulation**: Placeholder only (planned for Phase 4)

## Roadmap

### Phase 1 (Current)
- ✅ Project structure
- ✅ Python backend with FastAPI
- ✅ File management API
- ✅ Lightweight SysML parser
- ✅ Example browser API
- ✅ Translation/diagnostics API
- ✅ Basic tests
- ⏳ React frontend

### Phase 2
- Add Monaco editor integration
- Add model viewer (Mermaid/React Flow)
- Add file tree browser
- Add diagnostics panel
- Connect frontend to backend

### Phase 3
- Improve parser accuracy
- Add model export (JSON, Mermaid)
- Add project templates
- Add settings persistence

### Phase 4
- Integrate SysML v2 Pilot Implementation
- Integrate SysML v2 API Services
- Add simulation capabilities
- Add Jupyter integration

## Contributing

This is a personal learning sandbox. See `docs/architecture.md` for design details.

## Resources

- **SysML v2 Release**: https://github.com/Systems-Modeling/SysML-v2-Release
- **SysML v2 Specification**: https://www.omg.org/spec/SysML/
- **Pilot Implementation**: https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation

## License

Educational/personal use. See individual dependencies for their licenses.
