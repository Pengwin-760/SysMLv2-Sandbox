#!/bin/bash
# Start the SysML v2 Sandbox backend server

cd "$(dirname "$0")/apps/server"

# Activate virtual environment and start server
if [ -f ".venv/bin/python" ]; then
    echo "Starting SysML v2 Sandbox API server..."
    echo "API Docs will be available at: http://localhost:8000/docs"
    echo ""

    # Use python -m uvicorn to avoid path issues
    .venv/bin/python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
else
    echo "Error: Virtual environment not found. Please run setup first."
    echo "Run: cd apps/server && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt"
    exit 1
fi
