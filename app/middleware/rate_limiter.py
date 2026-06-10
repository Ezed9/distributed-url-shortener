"""
app/middleware/rate_limiter.py

Sliding window rate limiter using Redis Sorted Sets.
Applied globally as a Starlette middleware.
Implement this in Phase 7 (Rate Limiting).

Redis key: rate:{identifier}:{endpoint}
Algorithm:
  1. ZREMRANGEBYSCORE — remove expired entries
  2. ZCARD            — count requests in current window
  3. If >= limit: return 429
  4. ZADD             — record this request
  5. EXPIRE           — auto-cleanup key
"""
# TODO: Implement RateLimiterMiddleware(BaseHTTPMiddleware)
#   — identify by user_id (authenticated) or IP (unauthenticated)
#   — add X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset headers
#   — return 429 with Retry-After header on limit breach
