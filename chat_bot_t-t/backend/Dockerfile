# Backend Dockerfile (FastAPI/Django)
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source
COPY backend/ .

# Expose API port
EXPOSE 8000

# Start backend server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
