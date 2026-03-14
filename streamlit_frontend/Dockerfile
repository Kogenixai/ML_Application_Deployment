# ============================================================
# 🐳 Dockerfile for Streamlit Frontend
# ============================================================
# This Dockerfile creates a containerized Streamlit application
# that connects to the FastAPI backend for API interactions.
# The backend URL is injected at runtime via the FASTAPI_URL
# environment variable (set in docker-compose.yml).
# ============================================================

# ------------------------------------------------------------
# Stage 1: Base Python Image
# ------------------------------------------------------------
# Use Python 3.11 slim version for optimal balance between
# functionality and image size.
FROM python:3.11-slim

# ------------------------------------------------------------
# Stage 2: Set Working Directory
# ------------------------------------------------------------
# Create and set the working directory for the application.
# All subsequent COPY/RUN commands are relative to /app.
WORKDIR /app

# ------------------------------------------------------------
# Stage 3: Copy Requirements File
# ------------------------------------------------------------
# Copy requirements.txt first to leverage Docker layer caching.
# If dependencies don't change, Docker reuses this layer in rebuilds,
# significantly speeding up subsequent builds.
COPY requirements.txt .

# ------------------------------------------------------------
# Stage 4: Install Python Dependencies
# ------------------------------------------------------------
# Install all required Python packages.
# --no-cache-dir: Don't store pip cache (reduces image size).
# --upgrade pip: Ensure we have the latest pip version.
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ------------------------------------------------------------
# Stage 5: Copy Application Code
# ------------------------------------------------------------
# Copy app.py and all supporting files into the container.
COPY . .

# ------------------------------------------------------------
# Stage 6: Create Streamlit Config Directory
# ------------------------------------------------------------
# Streamlit stores its configuration under .streamlit/.
# Pre-create the directory to avoid permission issues at runtime.
RUN mkdir -p /home/streamlituser/.streamlit

# ------------------------------------------------------------
# Stage 7: Configure Streamlit Settings
# ------------------------------------------------------------
# Write config.toml for optimal Docker performance:
#   headless = true           → no browser auto-launch inside container
#   enableCORS = false        → allow cross-origin requests from the host
#   enableXsrfProtection = false → disable XSRF for containerised use
#   port = 8501               → matches the EXPOSE directive below
RUN echo "\
[general]\n\
email = \"\"\n\
\n\
[server]\n\
headless = true\n\
enableCORS = false\n\
enableXsrfProtection = false\n\
port = 8501\n\
" > /home/streamlituser/.streamlit/config.toml

# ------------------------------------------------------------
# Stage 8: Expose Port
# ------------------------------------------------------------
# Streamlit default port is 8501. This is where the web interface
# will be accessible.
# Note: EXPOSE is documentation only; actual port mapping is done
# via -p flag (docker run) or the ports section in docker-compose.yml.
EXPOSE 8501

# ------------------------------------------------------------
# Stage 9: Start Application
# ------------------------------------------------------------
# CMD: Command executed when the container starts.
# streamlit run app.py      → entry point for the Streamlit app.
# --server.address 0.0.0.0  → listen on all interfaces (required for Docker).
# --server.port 8501         → must match the EXPOSE port above.
# --browser.gatherUsageStats false → disable Streamlit telemetry.
CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0", "--server.port", "8501", "--browser.gatherUsageStats", "false"]

# ============================================================
# 📝 Build & Run Instructions (standalone):
# ============================================================
# Build image:   docker build -t streamlit-frontend .
# Run container: docker run -p 8501:8501 \
#                  -e FASTAPI_URL=http://localhost:8000 \
#                  streamlit-frontend
# App URL:       http://localhost:8501
#
# Recommended: use docker-compose.yml at the project root to
# run both backend and frontend together on a shared network.
# ============================================================
