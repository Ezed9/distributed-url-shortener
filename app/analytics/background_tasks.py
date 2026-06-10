"""
app/analytics/background_tasks.py

FastAPI BackgroundTask functions for async analytics recording.
These run AFTER the response is sent — never block the redirect.
Implement this in Phase 5 (Analytics).
"""
# TODO: Implement background task functions:
#   async def record_click_event(url_id, ip, user_agent, referer, db_session_factory)
#     — creates its own DB session (can't reuse request session after response)
#     — calls analytics_repository.record_click()
#     — calls url_repository.increment_click_count()
