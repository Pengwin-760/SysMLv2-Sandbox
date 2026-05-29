#!/bin/bash

echo "🚀 Starting SysML v2 Sandbox Frontend..."
echo ""

cd "$(dirname "$0")/apps/web"

if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed!"
    echo ""
    echo "Please install Node.js first:"
    echo "  curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -"
    echo "  sudo apt-get install -y nodejs"
    echo ""
    exit 1
fi

if ! command -v npm &> /dev/null; then
    echo "❌ npm is not installed!"
    exit 1
fi

if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies (this may take a few minutes)..."
    npm install
    echo ""
fi

echo "✅ Node.js: $(node --version)"
echo "✅ npm: $(npm --version)"
echo ""
echo "🌐 Starting Vite dev server..."
echo "📝 Frontend will be available at: http://localhost:5173"
echo ""
echo "⚠️  Make sure the backend is running on http://localhost:8000"
echo ""

npm run dev
