#!/bin/bash
# First-time push to GitHub

echo "🔍 Checking Git status..."
git status

echo ""
echo "📝 This will stage ALL files and create the initial commit."
read -p "Continue? (y/n) " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ Aborted"
    exit 1
fi

echo ""
echo "📝 Staging all files..."
git add .

echo ""
echo "💾 Creating initial commit..."
git commit -m "Initial commit: SysML v2 Sandbox with Evaluation Lab"

echo ""
echo "🚀 Pushing to GitHub (main branch)..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo "🌐 View your repository at: https://github.com/Pengwin-760/SysMLv2-Sandbox"
else
    echo ""
    echo "❌ Push failed. You may need to authenticate with GitHub."
    echo ""
    echo "Run one of these commands to authenticate:"
    echo "  gh auth login                    # GitHub CLI (recommended)"
    echo "  git config credential.helper store  # Use Git credential manager"
    echo ""
    echo "Then try again: ./scripts/git-first-push.sh"
fi
