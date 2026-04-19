#!/bin/bash
set -e

echo "Starting LLM API Gateway & Dashboard..."

# 1. Start Mock Providers
echo "Starting Mock Providers..."
python /workspace/backend/mock_cheap.py 8001 > /dev/null 2>&1 &
MOCK1_PID=$!
python /workspace/backend/mock_advanced.py 8002 > /dev/null 2>&1 &
MOCK2_PID=$!

# 2. Setup and Start Backend
echo "Setting up Backend..."
cd /workspace/backend
pip install -r requirements.txt
pip install requests
rm -f llm_gateway.db
python -c "from database import engine, Base; Base.metadata.create_all(bind=engine)"

# Start Backend Server
uvicorn main:app --host 0.0.0.0 --port 8000 > /dev/null 2>&1 &
BACKEND_PID=$!

# Wait for backend to be ready
sleep 3

# Run Seed Data
echo "Seeding Database..."
python seed.py

# 3. Setup and Start Frontend
echo "Setting up Frontend..."
cd /workspace/frontend
npm install
npm run dev -- --port 3000 --host 0.0.0.0 > /dev/null 2>&1 &
FRONTEND_PID=$!

echo ""
echo "=========================================================="
echo "🚀 LLM API Gateway & Dashboard is running!"
echo "👉 Dashboard UI: http://localhost:3000"
echo "👉 API Gateway: http://localhost:8000/v1/chat/completions"
echo "👉 API Docs: http://localhost:8000/docs"
echo "=========================================================="
echo "Use the API Key from /workspace/backend/test_api_key.txt to authenticate."
echo "Press Ctrl+C to stop all services."

# Wait for all background processes
wait
