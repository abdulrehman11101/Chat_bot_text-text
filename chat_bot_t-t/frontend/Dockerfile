# Frontend Dockerfile (React/Vite/Next.js)
FROM node:18-alpine

WORKDIR /app

# Install dependencies
COPY frontend/package*.json ./
RUN npm install

# Copy frontend source
COPY frontend/ .

# Build production assets
RUN npm run build

# Expose port
EXPOSE 3000

# Start frontend
CMD ["npm", "run", "dev"]
