"""
app/routes/auth.py

Authentication route handlers.
Thin HTTP layer — delegates all logic to AuthService.
Implement this in Phase 4 (Authentication).

Endpoints:
  POST /api/v1/auth/signup  — create account
  POST /api/v1/auth/login   — get JWT token
  GET  /api/v1/auth/me      — get current user (protected)
"""
from fastapi import APIRouter

router = APIRouter()

# TODO: Implement signup, login, me endpoints
