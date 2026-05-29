#!/bin/bash
# Quick commit and push workflow

if [ -z "$1" ]; then
    echo "Usage: ./scripts/git-save.sh \"Your commit message\""
    exit 1
fi

echo "📝 Staging changes..."
git add .

echo ""
echo "💾 Committing..."
git commit -m "$1"

echo ""
echo "🚀 Pushing to GitHub..."
git push

echo ""
echo "✅ Done!"
