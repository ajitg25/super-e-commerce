#!/bin/bash

# Script to run both backend and frontend together

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}================================${NC}"
echo -e "${BLUE}  Multi E-commerce Price Comparison${NC}"
echo -e "${BLUE}================================${NC}"
echo ""

# Function to cleanup on exit
cleanup() {
    echo -e "\n${YELLOW}Shutting down servers...${NC}"
    kill $(lsof -ti:8000) 2>/dev/null
    kill $(lsof -ti:3000) 2>/dev/null
    echo -e "${GREEN}✓ Servers stopped${NC}"
    exit 0
}

trap cleanup SIGINT SIGTERM

# Check if backend exists
if [ ! -d "backend" ]; then
    echo -e "${YELLOW}⚠️  Backend directory not found${NC}"
    exit 1
fi

# Check if frontend exists
if [ ! -d "frontend" ]; then
    echo -e "${YELLOW}⚠️  Frontend directory not found${NC}"
    exit 1
fi

# Start backend
echo -e "${BLUE}🚀 Starting Backend...${NC}"
cd backend
poetry run python main.py > /tmp/backend.log 2>&1 &
BACKEND_PID=$!
cd ..

sleep 3

# Check if backend started
if lsof -ti:8000 > /dev/null; then
    echo -e "${GREEN}✓ Backend running on http://localhost:8000${NC}"
else
    echo -e "${YELLOW}⚠️  Backend failed to start. Check /tmp/backend.log${NC}"
    exit 1
fi

# Start frontend
echo -e "${BLUE}🚀 Starting Frontend...${NC}"
cd frontend
npm run dev > /tmp/frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..

sleep 5

# Check if frontend started
if lsof -ti:3000 > /dev/null; then
    echo -e "${GREEN}✓ Frontend running on http://localhost:3000${NC}"
else
    echo -e "${YELLOW}⚠️  Frontend failed to start. Check /tmp/frontend.log${NC}"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo ""
echo -e "${GREEN}================================${NC}"
echo -e "${GREEN}  🎉 Both servers are running!${NC}"
echo -e "${GREEN}================================${NC}"
echo ""
echo -e "  📱 Frontend:  ${BLUE}http://localhost:3000${NC}"
echo -e "  🔌 Backend:   ${BLUE}http://localhost:8000${NC}"
echo -e "  📚 API Docs:  ${BLUE}http://localhost:8000/docs${NC}"
echo ""
echo -e "${YELLOW}Press Ctrl+C to stop both servers${NC}"
echo ""
echo -e "Logs:"
echo -e "  Backend:  /tmp/backend.log"
echo -e "  Frontend: /tmp/frontend.log"
echo ""

# Keep script running
wait

