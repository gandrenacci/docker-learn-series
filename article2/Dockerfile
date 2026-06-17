# Dockerfile with optimized caching and build arguments
# Article 2: Building Images You Can Trust

# ============================================================
# Build arguments: set at build-time, not available at runtime
# Note: ARG before FROM is only available for the FROM instruction
# ============================================================
ARG PYTHON_VERSION=3.12

# Base image using the build argument
FROM python:${PYTHON_VERSION}-slim

# Re-declare ARG after FROM to make it available in this stage
ARG APP_VERSION=dev

# ============================================================
# Metadata labels (best practice for tracking)
# ============================================================
LABEL org.opencontainers.image.version="${APP_VERSION}"
LABEL org.opencontainers.image.description="Hello API - Docker Series Article 2"
LABEL maintainer="AI Bistrot <medium@example.com>"

# ============================================================
# System dependencies (rarely change → cached effectively)
# ============================================================
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# ============================================================
# Python dependencies FIRST (change less frequently than code)
# This is the KEY caching optimization:
# - requirements.txt changes → rebuild from here
# - main.py changes → reuse this layer
# ============================================================
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ============================================================
# Application code LAST (changes most frequently)
# ============================================================
COPY main.py .

# ============================================================
# Runtime configuration: set at build-time but overridable
# ============================================================
ENV APP_VERSION=${APP_VERSION}

# ============================================================
# Health check (Docker will check if the app is alive)
# ============================================================
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Expose port
EXPOSE 8000

# Default command
CMD ["python", "main.py"]