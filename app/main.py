"""
app/main.py

FastAPI application factory.
- Creates the app instance
- Registers all routers
- Attaches middleware
- Defines startup/shutdown lifecycle events

Keep this file thin — no business logic here.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

# TODO: Import and include routers as you build each phase
# from app.routes import auth, urls, analytics, redirect


def create_application() -> FastAPI:
    application = FastAPI(
        title="Distributed URL Shortener",
        description="A production-grade URL shortening service with analytics, "
                    "Redis caching, JWT authentication, and rate limiting.",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # CORS — restrict origins in production
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Tighten in production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # TODO: Add rate limiter middleware (Phase 7)
    # application.add_middleware(RateLimiterMiddleware)

    # TODO: Register routers (add each as you build its phase)
    # application.include_router(auth.router, prefix="/api/v1/auth", tags=["Auth"])
    # application.include_router(urls.router, prefix="/api/v1/urls", tags=["URLs"])
    # application.include_router(analytics.router, prefix="/api/v1/analytics", tags=["Analytics"])
    # application.include_router(redirect.router, tags=["Redirect"])

    return application


app = create_application()


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint — used by Docker and load balancers."""
    return {"status": "ok", "env": settings.app_env}
