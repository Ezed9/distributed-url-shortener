"""
app/services/url_service.py

Business logic for URL shortening.
Handles short code generation, collision checking, expiry validation.
Implement this in Phase 2 (Core URL Shortener).
"""
# TODO: Implement URLService class with methods:
#   shorten(db, user_id, request) -> URL   — generate code, check collision, save
#   get_redirect_url(db, cache, code) -> str — Redis-first lookup with cache-aside
#   update(db, user_id, url_id, data) -> URL — validate ownership, update, invalidate cache
#   delete(db, cache, user_id, url_id)     — validate ownership, soft delete, invalidate cache
#   list_urls(db, user_id, page, limit)    — paginated user URL list
