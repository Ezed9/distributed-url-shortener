"""
app/cache/cache_service.py

Redis cache operations with TTL strategy.
All Redis reads/writes go through this service — never call Redis directly from routes.
Implement this in Phase 5 (Redis Caching).

Key patterns:
  url:{short_code}         → JSON: {original_url, expires_at, is_active}  TTL: 3600s
  rate:{user_id}:{window}  → Sorted Set for sliding window rate limiting
"""
# TODO: Implement CacheService class with methods:
#   get_url(redis, short_code) -> dict | None
#   set_url(redis, short_code, url_data, ttl)
#   delete_url(redis, short_code)
