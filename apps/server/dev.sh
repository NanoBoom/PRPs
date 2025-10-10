#!/bin/bash

# Start client dev server in background
echo "Starting Vue dev server..."
cd client
npm run dev &
CLIENT_PID=$!
cd ..

# Start Bun server
echo "Starting Bun API server..."
bun --watch index.ts &
SERVER_PID=$!

# Function to kill both processes
cleanup() {
    echo "Shutting down..."
    kill $CLIENT_PID $SERVER_PID 2>/dev/null
    exit
}

# Set trap for clean shutdown
trap cleanup INT TERM

echo "Development servers running:"
echo "  - Vue client: http://localhost:5173"
echo "  - API server: http://localhost:4000"
echo "Press Ctrl+C to stop both servers"

# Wait for both processes
wait $CLIENT_PID $SERVER_PID