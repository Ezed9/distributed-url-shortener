"""
app/services/auth_service.py

Business logic for authentication.
Handles password hashing, token creation, and user validation.
Implement this in Phase 4 (Authentication).
"""
# TODO: Implement AuthService class with methods:
#   signup(db, signup_data) -> User       — hash password, check duplicates, create user
#   login(db, login_data) -> TokenResponse — verify password, issue JWT
#   get_current_user(db, token) -> User   — decode JWT, fetch user
