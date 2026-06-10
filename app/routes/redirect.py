"""
app/routes/redirect.py

URL redirect handler — the hot path.
This is the most performance-sensitive endpoint in the system.
Implement this in Phase 2 (Core URL Shortener), enhance in Phase 5 (Redis).

Endpoint:
  GET /{short_code} — 302 redirect to original URL (public, no auth required)

Flow:
  1. Check Redis cache (cache hit → immediate redirect)
  2. On cache miss: query PostgreSQL
  3. Validate expiry (410 Gone if expired)
  4. Warm Redis cache
  5. Add BackgroundTask for analytics
  6. Return 302 redirect
"""
from fastapi import APIRouter

router = APIRouter()

# TODO: Implement redirect endpoint
