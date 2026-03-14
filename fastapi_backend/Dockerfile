# ============================================================
# 🐳 Dockerfile for FastAPI Backend
# ============================================================
# This Dockerfile creates a containerized FastAPI application
# with ML models for predictions and student management APIs.
# ============================================================

# ------------------------------------------------------------
# Stage 1: Base Python Image
# ------------------------------------------------------------
# Use Python 3.11 slim version for smaller image size.
# 'slim' variant excludes unnecessary packages, reducing image size.
FROM python:3.11-slim

# ------------------------------------------------------------
# Stage 2: Set Working Directory
# ------------------------------------------------------------
# Create and set the working directory inside the container.
# All subsequent commands will be executed relative to this directory.
WORKDIR /app

# ------------------------------------------------------------
# Stage 3: Copy Requirements File
# ------------------------------------------------------------
# Copy requirements.txt FIRST (before copying all files).
# This leverages Docker's layer caching mechanism:
# - If requirements.txt hasn't changed, Docker uses cached layers.
# - Speeds up subsequent builds significantly.
COPY requirements.txt .

# ------------------------------------------------------------
# Stage 4: Install Python Dependencies
# ------------------------------------------------------------
# Install all Python packages specified in requirements.txt.
# --no-cache-dir: Reduces image size by not storing pip cache.
# --upgrade pip: Ensures pip is using the latest version.
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ------------------------------------------------------------
# Stage 5: Copy Application Code
# ------------------------------------------------------------
# Copy all application files into the container.
# This includes main.py and the models/ directory with .pkl files.
COPY . .

# ------------------------------------------------------------
# Stage 6: Expose Port
# ------------------------------------------------------------
# Expose port 8000 for the FastAPI application.
# This is the port where uvicorn will serve the application.
# Note: EXPOSE is documentation only; actual port mapping is done
# via -p flag (docker run) or the ports section in docker-compose.yml.
EXPOSE 8000

# ------------------------------------------------------------
# Stage 7: Start Application
# ------------------------------------------------------------
# CMD: Default command executed when the container starts.
# uvicorn: ASGI server for FastAPI.
# main:app  → module 'main', FastAPI instance named 'app'.
# --host 0.0.0.0: Listen on all network interfaces (required for Docker).
# --port 8000: Port number for the application.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# ============================================================
# 📝 Build & Run Instructions (standalone):
# ============================================================
# Build image:   docker build -t fastapi-backend .
# Run container: docker run -p 8000:8000 fastapi-backend
# Swagger UI:    http://localhost:8000/docs
#
# Recommended: use docker-compose.yml at the project root to
# run both backend and frontend together on a shared network.
# ============================================================
