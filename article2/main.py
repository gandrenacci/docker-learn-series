"""
FastAPI Hello World - Article 2: Building Images You Can Trust
This version demonstrates build arguments and environment variables.
"""
from fastapi import FastAPI
import logging
import sys
import os

# Configure logging to stdout (Docker's preferred contract)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)

logger = logging.getLogger(__name__)

# Read version from environment (set via ARG→ENV in Dockerfile)
APP_VERSION = os.getenv("APP_VERSION", "unknown")

app = FastAPI(
    title="Hello API",
    version=APP_VERSION,
    description="Docker Series - Article 2: Caching, Tagging, and Reproducibility"
)

@app.get("/")
def read_root():
    logger.info("Root endpoint called")
    return {
        "message": "Hello from Docker!",
        "version": APP_VERSION,
        "status": "running"
    }

@app.get("/health")
def health_check():
    """Health check endpoint for Docker HEALTHCHECK"""
    return {"status": "healthy", "version": APP_VERSION}

@app.get("/info")
def info():
    """Detailed information about the running container"""
    import platform
    logger.info("Info endpoint called")
    return {
        "version": APP_VERSION,
        "python_version": platform.python_version(),
        "platform": platform.system(),
    }

if __name__ == "__main__":
    import uvicorn
    logger.info(f"Starting FastAPI application (version: {APP_VERSION})...")
    uvicorn.run(app, host="0.0.0.0", port=8000)