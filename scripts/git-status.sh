#!/bin/bash
# Show Git repository status

echo "🔍 Git Status:"
echo ""
git status

echo ""
echo "📊 Recent Commits:"
git log --oneline -5 2>/dev/null || echo "No commits yet"

echo ""
echo "🌐 Remote:"
git remote -v
