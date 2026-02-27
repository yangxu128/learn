#!/bin/bash

echo "Starting Knowledge Learning Platform..."

cd /workspace/backend
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

cd /workspace/frontend
npm run dev -- --host 0.0.0.0 --port 5173 &
FRONTEND_PID=$!

echo "Backend running on port 8000 (PID: $BACKEND_PID)"
echo "Frontend running on port 5173 (PID: $FRONTEND_PID)"

wait
