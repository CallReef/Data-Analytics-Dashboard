#!/bin/bash

# Data Analytics Dashboard - Backend Environment Activation Script

echo "🚀 Activating Python virtual environment..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Creating one..."
    python3 -m venv venv
    echo "✅ Virtual environment created!"
fi

# Activate virtual environment
source venv/bin/activate

echo "✅ Virtual environment activated!"
echo "📍 Current directory: $(pwd)"
echo "🐍 Python version: $(python --version)"
echo "📦 Pip version: $(pip --version)"

echo ""
echo "💡 To start the FastAPI server, run:"
echo "   uvicorn main:app --reload --host 0.0.0.0 --port 8000"
echo ""
echo "💡 To deactivate the environment, run:"
echo "   deactivate"
echo ""
echo "💡 To install new packages, run:"
echo "   pip install package_name"