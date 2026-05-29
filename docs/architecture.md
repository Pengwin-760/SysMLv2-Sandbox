## SysML v2 Sandbox - Architecture

### Design Principles

1. **Python for Application Logic**: Python is the primary implementation language for backend, services, parser wrapper, and future simulation
2. **SysML v2 for Modeling**: User-facing modeling language is standard SysML v2 textual notation (`.sysml`, `.kerml` files)
3. **MVP First**: Start with lightweight implementation, design for future integration with official tooling
4. **Modular Architecture**: Keep components loosely coupled with clear interfaces
5. **Local-First**: Filesystem-backed workspace, no required cloud dependencies

### Architecture Layers

```
┌─────────────────────────────────────────────────────────┐
│                     Frontend (React)                     │
│  - Monaco Editor (SysML syntax)                         │
│  - File Manager                                         │
│  - Model Viewer (Mermaid/React Flow)                   │
│  - Diagnostics Panel                                    │
└─────────────────────────────────────────────────────────┘
                         │ REST API (JSON)
┌─────────────────────────────────────────────────────────┐
│                   Backend (FastAPI)                      │
│  ┌─────────────────────────────────────────────────┐   │
│  │              API Endpoints                       │   │
│  │  - Files: CRUD operations                       │   │
│  │  - Examples: Browse/copy from SysML-v2-Release  │   │
│  │  - Translate: Parse & validate                  │   │
│  └─────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────┐   │
│  │              Services Layer                      │   │
│  │  - WorkspaceService: File management            │   │
│  │  - ReleaseRepoService: Examples/libraries       │   │
│  │  - TranslatorService: Parse SysML               │   │
│  │  - DiagnosticsService: Syntax checking          │   │
│  │  - SimulationService: (Future)                  │   │
│  └─────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────┐   │
│  │              Parser Layer                        │   │
│  │  - ModelTranslator (Interface)                  │   │
│  │  - LightweightSysMLParser (MVP)                 │   │
│  │  - TODO: Official parser integration            │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
                         │
┌─────────────────────────────────────────────────────────┐
│                  Filesystem Layer                        │
│  - workspace/user/: User models                         │
│  - workspace/examples/: Copied examples                 │
│  - external/SysML-v2-Release/: Official repo           │
└─────────────────────────────────────────────────────────┘
```

### Data Flow

#### 1. Edit SysML File
```
User edits in Monaco → POST /files/save → WorkspaceService 
→ Write to workspace/user/*.sysml
```

#### 2. Parse & Visualize
```
User clicks "Validate" → POST /translate/parse → TranslatorService
→ LightweightSysMLParser → Extract structure → Return JSON + graph + Mermaid
→ Frontend renders in Model Viewer
```

#### 3. Browse Examples
```
User opens Example Browser → GET /examples/list → ReleaseRepoService
→ Scan external/SysML-v2-Release/sysml/src/examples → Return file list
→ User selects example → POST /examples/read → Return content (read-only)
→ User clicks "Copy to Workspace" → POST /examples/copy → Copy to workspace/user/
```

### Parser Strategy

**Current (Phase 1)**: Lightweight regex-based parser
- Extracts: packages, parts, requirements, attributes, actions, imports
- Provides: element list, outline tree, graph data, basic diagnostics
- Does NOT: Full semantic validation, type checking, constraint evaluation

**Future (Phase 2-3)**: Official SysML v2 tooling integration
- Option 1: SysML v2 Pilot Implementation (Java-based)
- Option 2: SysML v2 API Services
- Option 3: Python bindings if available

**Interface**: `ModelTranslator`
- Input: SysML text (string)
- Output: Structured JSON (elements, outline, graph, diagnostics)
- Implementations are swappable

### Security

- **Path Validation**: All file paths validated to prevent traversal
- **Extension Whitelist**: Only `.sysml`, `.kerml`, `.txt`, `.md` allowed
- **Size Limits**: Max file size configurable (default 10MB)
- **Read-Only Repository**: SysML-v2-Release accessed read-only
- **No Code Execution**: Parser does not execute user code (yet)

### Extensibility Points

1. **Parser Interface**: Swap lightweight parser for official implementation
2. **Model Viewer**: Pluggable visualization backends (Mermaid, React Flow, D3)
3. **Simulation Hook**: Add Python-based simulation modules
4. **Export Formats**: Add exporters (JSON, XMI, Python, etc.)
5. **Integration Points**: Jupyter, SysML v2 API, external validators

### Technology Choices

#### Backend
- **FastAPI**: Modern Python web framework, automatic OpenAPI docs
- **Pydantic**: Type-safe data validation and serialization
- **pathlib**: Modern Python path handling
- **pytest**: Testing framework

#### Frontend (Phase 2)
- **React + TypeScript**: Type-safe component-based UI
- **Vite**: Fast build tool and dev server
- **Monaco Editor**: VS Code's editor for syntax highlighting
- **Mermaid**: Diagram generation from text
- **React Flow** (optional): Interactive graph visualization

#### Storage
- **Filesystem**: Direct file I/O, no database needed for MVP
- **Future**: SQLite for metadata/indexing if needed

### Performance Considerations

- **Lazy Loading**: Parse files on-demand, not on startup
- **Caching**: Cache parsed results (future)
- **Streaming**: Use async/await for I/O operations
- **Background Tasks**: Long-running operations (future)

### Error Handling

- **Graceful Degradation**: Show partial results if parsing fails
- **Clear Messages**: User-friendly error messages
- **Logging**: Structured logs for debugging
- **Validation**: Input validation at API boundary

### Testing Strategy

1. **Unit Tests**: Parser, services, utilities (pytest)
2. **Integration Tests**: API endpoints (pytest + httpx)
3. **Manual Testing**: Frontend interactions
4. **Example Files**: Test against SysML-v2-Release examples

### Deployment (Future)

- **Local**: Direct execution (uvicorn + npm dev)
- **Docker**: Containerized deployment (future)
- **Electron**: Desktop app packaging (future)

### Migration Path to Official Tooling

When official SysML v2 Python bindings or API become available:

1. Create new implementation of `ModelTranslator` interface
2. Add configuration to switch parser backend
3. Run tests to ensure API compatibility
4. Gradually migrate features
5. Deprecate lightweight parser

The architecture is designed to make this transition seamless for end users.
