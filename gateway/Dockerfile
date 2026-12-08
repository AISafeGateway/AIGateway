# Minimal FastAPI + uvicorn image for AI Firewall (gateway only).
# Build context is the gateway/ folder (see docker-compose.yml).

FROM python:3.12-slim

WORKDIR /app

# Better logs and no .pyc files in the container.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Create a non-root user for safer runtime.
RUN useradd --create-home appuser

# Install dependencies first for better layer caching.
# requirements.txt lives in app/ because that is where the code lives.
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Application code.
COPY app ./app

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
