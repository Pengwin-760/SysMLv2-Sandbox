# SysML v2 Sandbox - Quick Start Guide

## 🚀 Start the Backend (Right Now!)

```bash
cd /home/wsl-user/projects/sysmlv2-sandbox
./start_backend.sh
```

Then open in your browser:
- **Interactive API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 🧪 Test the API

In a new terminal:

```bash
cd /home/wsl-user/projects/sysmlv2-sandbox

# Install requests if needed
pip install requests

# Run API tests
python3 test_api.py
```

## 📝 Try the Parser

### Using curl:

```bash
curl -X POST http://localhost:8000/translate/parse \
  -H "Content-Type: application/json" \
  -d '{
    "content": "package Vehicle { part def Car { attribute mass; } }"
  }'
```

### Using the interactive docs:

1. Go to http://localhost:8000/docs
2. Expand `POST /translate/parse`
3. Click "Try it out"
4. Paste this SysML content:

```sysml
package VehicleExample {
    part def Vehicle {
        attribute mass;
        attribute speed;
        
        part engine {
            doc /* Engine subsystem */
        }
    }
    
    requirement <'REQ-001'> SafetyRequirement {
        doc /* Vehicle shall meet safety standards */
    }
}
```

5. Click "Execute"
6. See the parsed structure, outline, and Mermaid diagram!

## 📂 Browse Your Files

```bash
# List all files in workspace
curl http://localhost:8000/files/list

# Read the hello.sysml example
curl -X POST http://localhost:8000/files/read \
  -H "Content-Type: application/json" \
  -d '{"path": "hello.sysml"}'
```

## 🔍 Browse SysML Examples

```bash
# Check repository availability
curl http://localhost:8000/examples/available

# List all SysML examples
curl http://localhost:8000/examples/list?example_type=sysml | python3 -m json.tool

# Read the Camera example
curl -X POST http://localhost:8000/examples/read \
  -H "Content-Type: application/json" \
  -d '{"path": "Camera Example/Camera.sysml", "type": "sysml"}'
```

## 🧰 Development Commands

### Run Tests
```bash
cd apps/server
source .venv/bin/activate
PYTHONPATH=/home/wsl-user/projects/sysmlv2-sandbox/apps/server pytest -v
```

### Check API Health
```bash
curl http://localhost:8000/health
```

### View Logs
The backend logs to stdout, so you'll see them in the terminal where you started the server.

## 📖 Next Steps

1. **Explore the API**: Visit http://localhost:8000/docs
2. **Read the docs**: Check out `README.md` and `docs/architecture.md`
3. **See Phase 1 results**: Read `PHASE1_COMPLETE.md`
4. **Install Node.js** (for frontend Phase 2):
   ```bash
   wget -qO- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash
   source ~/.bashrc
   nvm install --lts
   ```

## 🐛 Troubleshooting

### Server won't start
```bash
# Make sure you're in the right directory
cd /home/wsl-user/projects/sysmlv2-sandbox

# Check if venv exists
ls apps/server/.venv

# If not, create it:
cd apps/server
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Port 8000 already in use
```bash
# Find and kill the process
lsof -ti:8000 | xargs kill -9

# Or use a different port
cd apps/server
source .venv/bin/activate
uvicorn app.main:app --reload --port 8001
```

## ✨ What You Built

- ✅ FastAPI REST API backend
- ✅ SysML v2 lightweight parser
- ✅ File management system
- ✅ Example browser for SysML-v2-Release repo
- ✅ Model outline and graph generation
- ✅ Mermaid diagram generation
- ✅ Basic diagnostics
- ✅ 9 passing unit tests

**Total**: ~1,680 lines of tested, working Python code!
