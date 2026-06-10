"""
app/auth/dependencies.py

FastAPI dependency functions for route protection.
Use as: current_user: User = Depends(get_current_user)
Implement this in Phase 4 (Authentication).
"""
# TODO: Implement dependency:
#   get_current_user(token: str = Depends(oauth2_scheme), db = Depends(get_db)) -> User
#     — extracts token from Authorization header
#     — verifies JWT
#     — fetches and returns user from DB
#     — raises 401 if invalid
