# Stage 1: Build Vue client
FROM node:20-alpine AS client-builder

WORKDIR /app/client

# Copy package files
COPY client/package*.json ./

# Install dependencies (need all deps for build)
RUN npm ci

# Copy client source code
COPY client/ ./

# Build client
RUN npm run build

# Stage 2: Final image with Bun runtime
FROM oven/bun:1-alpine

WORKDIR /app

# Install dumb-init for proper signal handling
RUN apk add --no-cache dumb-init

# Copy package files and install production dependencies only
COPY package*.json ./
RUN bun install --production --frozen-lockfile

# Copy server source code (TypeScript files run directly with Bun)
COPY index.ts ./
COPY src/ ./src/

# Copy built client from builder stage
COPY --from=client-builder /app/client/dist ./client/dist

# Create data directory for database
RUN mkdir -p /app/data

# Use non-root user for security
USER bun

EXPOSE 4000

# Use dumb-init to handle signals properly
ENTRYPOINT ["dumb-init", "--"]
CMD ["bun", "run", "index.ts"]