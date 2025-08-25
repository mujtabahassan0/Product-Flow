FROM python:3.11-slim

WORKDIR /app

# Install system dependencies including netcat
RUN apt-get update && apt-get install -y \
    postgresql-client \
    netcat-traditional \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Create a non-root user
RUN useradd -m appuser && chown -R appuser:appuser /app

# Set execute permissions on start script
COPY start.sh .
RUN chmod 755 start.sh

USER appuser

# Expose port
EXPOSE 8000

# Run the application
CMD ["/bin/bash", "./start.sh"]