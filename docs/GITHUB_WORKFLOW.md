# GitHub Workflow Guide

## Repository

**URL:** https://github.com/Pengwin-760/SysMLv2-Sandbox

**Owner:** Pengwin-760  
**Default Branch:** main  
**Author Name:** Kyle Andrew

## Initial Setup

### 1. GitHub Authentication

Before you can push to GitHub, authenticate using GitHub CLI:

```bash
gh auth login
```

Follow the prompts:
1. Choose "GitHub.com"
2. Choose "HTTPS"
3. Authenticate via web browser
4. Complete authentication flow

Alternative: Use existing SSH key or Git credential manager if already configured.

### 2. Verify Remote

Check that the remote is configured correctly:

```bash
git remote -v
```

Should show:
```
origin	https://github.com/Pengwin-760/SysMLv2-Sandbox.git (fetch)
origin	https://github.com/Pengwin-760/SysMLv2-Sandbox.git (push)
```

### 3. First Push

Use the helper script:

```bash
./scripts/git-first-push.sh
```

Or manually:

```bash
git status
git add .
git commit -m "Initial commit: SysML v2 Sandbox with Evaluation Lab"
git push -u origin main
```

## Daily Workflow

### Check Status

See what's changed:

```bash
./scripts/git-status.sh
```

Or manually:

```bash
git status
git log --oneline -5
```

### Save Changes

Quick commit and push:

```bash
./scripts/git-save.sh "Your commit message here"
```

Or manually:

```bash
git add .
git commit -m "Your commit message here"
git push
```

### Best Commit Messages

Good:
- `"Add snippet library for SysML patterns"`
- `"Fix: Parse error handling in diagnostics"`
- `"Update README with Evaluation Lab docs"`

Avoid:
- `"updates"`
- `"fixes"`
- `"wip"`

## What to Commit

### ✅ Always Commit
- Source code (`.py`, `.ts`, `.tsx`, `.js`)
- Configuration files (`tsconfig.json`, `vite.config.ts`, `requirements.txt`)
- Documentation (`.md` files)
- Scripts (`scripts/*.sh`)
- Static assets (if applicable)
- `.gitignore`

### ❌ Never Commit
- **Virtual environments** (`apps/server/.venv/`)
- **Node modules** (`apps/web/node_modules/`)
- **Build outputs** (`apps/web/dist/`, `build/`)
- **Databases** (`*.db`, `*.sqlite`)
- **Environment files** (`.env`, `.env.local`)
- **Secrets** (tokens, API keys, passwords)
- **IDE files** (`.vscode/`, `.idea/`)
- **OS files** (`.DS_Store`, `Thumbs.db`)
- **Logs** (`*.log`)
- **Python cache** (`__pycache__/`, `*.pyc`)
- **External repos** (`external/SysML-v2-Release/`)
- **Temporary files** (`*.tmp`, `tmp/`)

## File Status Guide

### Check Before Committing

```bash
git status
```

Output meanings:
- **Untracked files** - New files not yet added to Git
- **Changes not staged** - Modified files not yet staged
- **Changes to be committed** - Files ready to commit

### Review Changes

See what changed:

```bash
git diff                    # Unstaged changes
git diff --staged           # Staged changes
git diff HEAD              # All changes
```

## Branch Management

### Current Branch

```bash
git branch
```

Should show: `* main`

### Create Feature Branch (Optional)

For experimental work:

```bash
git checkout -b feature/my-experiment
# Make changes
git add .
git commit -m "Experiment with X"
git push -u origin feature/my-experiment
```

### Switch Back to Main

```bash
git checkout main
git pull origin main
```

### Merge Feature Branch

```bash
git checkout main
git merge feature/my-experiment
git push
```

## Troubleshooting

### Authentication Failed

If push fails with authentication error:

```bash
gh auth login
# Or
gh auth refresh
```

### Merge Conflicts

If you get merge conflicts:

```bash
git status              # See conflicted files
# Edit files to resolve conflicts
git add <resolved-files>
git commit
git push
```

### Reset Last Commit (Before Push)

Made a mistake in last commit?

```bash
git reset --soft HEAD~1  # Undo commit, keep changes
# Make corrections
git add .
git commit -m "Corrected commit message"
```

### Undo Uncommitted Changes

Discard all local changes:

```bash
git checkout -- .       # Discard file changes
git clean -fd           # Remove untracked files
```

**Warning:** This deletes your work!

### Pull Latest Changes

```bash
git pull origin main
```

If conflicts, resolve and commit.

## Viewing History

### Recent Commits

```bash
git log --oneline -10
```

### Commit Details

```bash
git show <commit-hash>
```

### File History

```bash
git log --follow <file-path>
```

## .gitignore Rules

The `.gitignore` file prevents files from being tracked. Current rules:

- Python: `__pycache__/`, `.venv/`, `*.pyc`
- Node: `node_modules/`, `dist/`, `build/`
- Database: `*.db`, `*.sqlite`
- Environment: `.env`, `.env.local`
- IDE: `.vscode/`, `.idea/`
- External: `external/SysML-v2-Release/`
- Logs: `*.log`

### Add New Ignore Rule

Edit `.gitignore` and add:

```
# My custom rule
my-folder/
*.custom
```

Then commit:

```bash
git add .gitignore
git commit -m "Update gitignore rules"
git push
```

## Security Reminders

### NEVER Commit:
- Personal access tokens
- API keys
- Passwords
- SSH private keys
- Recovery codes
- 2FA codes
- Database with sensitive data
- `.env` files with secrets

### If You Accidentally Commit Secrets:
1. **Remove from history** (complex, requires rewriting history)
2. **Rotate/revoke** the exposed secret immediately
3. **Add to `.gitignore`** to prevent future mistakes

## Helper Scripts

Located in `scripts/`:

### `git-status.sh`
Shows Git status, recent commits, and remote info.

```bash
./scripts/git-status.sh
```

### `git-save.sh`
Quick commit and push workflow.

```bash
./scripts/git-save.sh "Your commit message"
```

### `git-first-push.sh`
First-time push to GitHub (includes confirmation).

```bash
./scripts/git-first-push.sh
```

## Best Practices

### Commit Often
- Small, focused commits are better than large ones
- Commit logical units of work
- One feature/fix per commit when possible

### Write Good Messages
- First line: Brief summary (50 chars or less)
- Blank line
- Detailed explanation if needed

Example:
```
Add Evaluation Lab metrics dashboard

Implements session metrics, workspace summary, and diagnostics
analytics. Uses SQLite for local storage and FastAPI for REST API.
```

### Review Before Pushing
Always check `git status` and `git diff` before pushing.

### Pull Before Push
If working with others, always pull before pushing:

```bash
git pull origin main
git push origin main
```

### Backup Important Work
Before destructive operations, create a backup branch:

```bash
git checkout -b backup-$(date +%Y%m%d)
git checkout main
```

## Common Workflows

### Daily Work Cycle

```bash
# Morning
git pull origin main

# Work on files...

# Check status
git status

# Stage and commit
git add .
git commit -m "Descriptive message"

# Push to GitHub
git push
```

### Before Taking a Break

```bash
git status
git add .
git commit -m "WIP: Save progress on feature X"
git push
```

### After Reviewing Changes

```bash
git diff
git add <specific-files>
git commit -m "Focused commit message"
git push
```

## GitHub Web Interface

Visit your repository:
https://github.com/Pengwin-760/SysMLv2-Sandbox

Features:
- **Code** - Browse files
- **Commits** - View history
- **Branches** - Manage branches
- **Settings** - Repository settings
- **README** - Project overview
- **Issues** - Track bugs/features (if enabled)

## Summary

- Use `gh auth login` to authenticate
- Use helper scripts for common operations
- Commit often with good messages
- Never commit secrets or build artifacts
- Review changes before pushing
- Pull before pushing if working with others

For help:
```bash
git help <command>
gh help
```
