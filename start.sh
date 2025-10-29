#!/bin/bash

# Data Analytics Dashboard Startup Script

echo "🚀 Starting Data Analytics Dashboard..."

# Check if Docker is available
if command -v docker &> /dev/null && command -v docker-compose &> /dev/null; then
    echo "📦 Starting with Docker Compose..."
    docker-compose up --build
else
    echo "🔧 Starting with local development servers..."
    
    # Start backend
    echo "Starting FastAPI backend..."
    cd backend
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    uvicorn main:app --reload --host 0.0.0.0 --port 8000 &
    BACKEND_PID=$!
    cd ..
    
    # Wait a moment for backend to start
    sleep 5
    
    # Start frontend
    echo "Starting Next.js frontend..."
    cd frontend
    npm install
    npm run dev &
    FRONTEND_PID=$!
    cd ..
    
    echo "✅ Services started!"
    echo "Backend: http://localhost:8000"
    echo "Frontend: http://localhost:3000"
    echo "API Docs: http://localhost:8000/docs"
    
    # Wait for user to stop
    echo "Press Ctrl+C to stop all services"
    wait
fi