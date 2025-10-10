#!/bin/bash
set -e

echo "Building Vue client..."
cd client
npm install
npm run build
cd ..

echo "Client build complete. Static files in client/dist/"
echo "Ready to start server with: bun index.ts"