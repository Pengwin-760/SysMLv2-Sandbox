# Project Moved

**Date**: 2026-05-28

## New Location

The SysML v2 Sandbox project has been moved from:
- **Old**: `/home/wsl-user/projects/Jama/sysmlv2-sandbox`
- **New**: `/home/wsl-user/projects/sysmlv2-sandbox`

## What Was Updated

✅ Project directory moved to parent `/projects` folder
✅ All documentation paths updated (README, QUICKSTART, PHASE1_COMPLETE)
✅ Start script updated to work with new location
✅ Tests verified: 9/9 passing ✓

## Current Status

Everything is fully functional at the new location!

### Start the Server
```bash
cd /home/wsl-user/projects/sysmlv2-sandbox
./start_backend.sh
```

### Run Tests
```bash
cd /home/wsl-user/projects/sysmlv2-sandbox/apps/server
PYTHONPATH=/home/wsl-user/projects/sysmlv2-sandbox/apps/server .venv/bin/python -m pytest -v
```

All paths in documentation have been updated to reflect the new location.
