"""
app/models/analytics.py

SQLAlchemy ORM model for the `analytics` table.
Implement this in Phase 5 (Analytics).

Note: Uses BIGSERIAL (Integer) PK — not UUID — for high-write insert performance.
"""
# TODO: Define Analytics model with fields:
#   id (BIGSERIAL, PK), url_id (FK → urls), clicked_at,
#   ip_address, user_agent, referer, country, device_type
