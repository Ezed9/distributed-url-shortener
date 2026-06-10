FROM python:3.12-slim AS base

# Prevents .pyc files and enables stdout/stderr flushing
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# ── Dependencies layer (cached unless requirements change) ──────────────────
FROM base AS dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# ── Final image ─────────────────────────────────────────────────────────────
FROM dependencies AS final
COPY . .

EXPOSE 8000

# start.sh handles migrations then starts the server
CMD ["sh", "scripts/start.sh"]
