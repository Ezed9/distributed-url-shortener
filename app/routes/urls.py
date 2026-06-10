"""
app/routes/urls.py

URL management route handlers.
Thin HTTP layer — delegates all logic to URLService.
Implement this in Phase 2 (Core URL Shortener).

Endpoints:
  POST   /api/v1/urls          — shorten a URL
  GET    /api/v1/urls          — list user's URLs (paginated)
  PATCH  /api/v1/urls/{url_id} — update URL
  DELETE /api/v1/urls/{url_id} — delete URL
"""
from fastapi import APIRouter

router = APIRouter()

# TODO: Implement URL CRUD endpoints
