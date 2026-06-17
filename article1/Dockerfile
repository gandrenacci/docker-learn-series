# Start from official Python slim image (smaller, fewer vulnerabilities)
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy and install dependencies FIRST (for caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code LAST (changes frequently)
COPY main.py .

# Expose port (documentation only, doesn't actually open the port)
EXPOSE 8000

# Default command
CMD ["python", "main.py"]