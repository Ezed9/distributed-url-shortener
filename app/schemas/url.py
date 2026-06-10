"""
app/schemas/url.py

Pydantic request/response schemas for URL management endpoints.
Implement this in Phase 2 (Core URL Shortener).
"""
# TODO: Define schemas:
#   ShortenRequest  — original_url, custom_alias (optional), expires_in_days (optional)
#   URLResponse     — id, short_code, short_url, original_url, click_count, expires_at, created_at
#   UpdateURLRequest — custom_alias (optional), expires_in_days (optional), is_active (optional)
#   URLListResponse — total, page, limit, urls: List[URLResponse]
