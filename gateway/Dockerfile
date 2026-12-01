# Minimal FastAPI + uvicorn image for AI Firewall (gateway only).
# No database, no secrets, no extra services. Future changes will extend this.

FROM python:3.12-slim

WORKDIR /app

# Create a non-root user for safer runtime.
RUN useradd --create-home appuser

# Install dependencies first for better layer caching.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Application code.
COPY app ./app

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
