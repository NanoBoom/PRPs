# Use the official Bun image as base
FROM oven/bun:1 AS base

# Set working directory
WORKDIR /app

# Copy package.json and bun.lock (if available)
COPY package.json ./

# Install dependencies
RUN bun install --frozen-lockfile

# Copy source code
COPY . .

# Expose the port (adjust if your app uses a different port)
EXPOSE 4000

# Set the default command
CMD ["bun", "start"]

