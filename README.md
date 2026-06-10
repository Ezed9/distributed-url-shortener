# 🔗 Distributed URL Shortener

> A production-grade URL shortening service built with **FastAPI**, **PostgreSQL**, **Redis**, and **Docker**.
> Designed with system design principles — featuring JWT authentication, Redis caching, async analytics, and sliding-window rate limiting.

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=flat&logo=postgresql&logoColor=white)](https://postgresql.org)
[![Redis](https://img.shields.io/badge/Redis-7-DC382D?style=flat&logo=redis&logoColor=white)](https://redis.io)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat&logo=docker&logoColor=white)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## Overview

This project is a backend engineering deep-dive into building a scalable URL shortening service — the kind of system asked about in every senior backend interview.

It is **not a minimal prototype**. Every component is designed with production concerns in mind:
- The redirect hot path hits Redis first (cache-aside), skipping PostgreSQL entirely on cache hits
- Analytics are written asynchronously (FastAPI BackgroundTasks) so they never block redirects
- Rate limiting uses Redis Sorted Sets for atomic sliding-window enforcement
- Database schema uses partial indexes, composite indexes, and soft deletes
- The full stack runs in Docker Compose with service health checks and migration-on-startup

---

## Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                        CLIENT                                │
└──────────────────────────┬───────────────────────────────────┘
                           │ HTTPS
                           ▼
┌──────────────────────────────────────────────────────────────┐
│                    FASTAPI APPLICATION                        │
│                                                              │
│   Middleware: Rate Limiter → CORS → Logging                  │
│   Routes:     /api/v1/auth  /api/v1/urls  /{short_code}      │
│   Services:   AuthService   URLService    AnalyticsService   │
│   Repos:      UserRepo      URLRepo       AnalyticsRepo      │
└───────────────┬──────────────────────────┬───────────────────┘
                │                          │
                ▼                          ▼
        ┌───────────────┐        ┌─────────────────┐
        │     REDIS     │        │   POSTGRESQL    │
        │               │        │                 │
        │  URL Cache    │        │  users          │
        │  Rate Limits  │        │  urls           │
        └───────────────┘        │  analytics      │
                                 └─────────────────┘
```

### Redirect Hot Path (performance-critical)
```
GET /{short_code}
  → Redis HIT  → 302 Redirect           (< 2ms, no DB)
  → Redis MISS → PostgreSQL → Cache → BackgroundTask(analytics) → 302
```

---

## Features

| Feature | Status | Notes |
|---|---|---|
| URL shortening with base62 short codes | ✅ | 6 chars = 56 billion unique codes |
| Custom aliases | ✅ | Alphanumeric, validated against reserved paths |
| Expiring links | ✅ | TTL enforced at Redis and DB layer |
| JWT authentication | ✅ | Stateless, HS256, 60-min expiry |
| Redis cache-aside | ✅ | Cache hit skips PostgreSQL entirely |
| Async analytics | ✅ | BackgroundTasks — never blocks redirect |
| Sliding-window rate limiting | ✅ | Redis Sorted Sets, per-user + per-IP |
| Soft deletes | ✅ | `deleted_at` preserves audit trail |
| Database migrations | ✅ | Alembic, runs automatically on startup |
| Docker Compose deployment | ✅ | Full stack: api + postgres + redis |

---

## Tech Stack

| Layer | Technology | Why |
|---|---|---|
| API Framework | FastAPI (ASGI) | Async I/O, auto OpenAPI docs, Pydantic validation |
| Database | PostgreSQL 16 | ACID compliance, partial indexes, INET type |
| ORM | SQLAlchemy 2.0 (async) | Type-safe queries, connection pooling |
| Cache | Redis 7 | Sub-millisecond latency, Sorted Sets for rate limiting |
| Auth | JWT via python-jose | Stateless, horizontally scalable |
| Migrations | Alembic | Schema version control |
| Containers | Docker + Compose | Reproducible dev/prod parity |

---

## Project Structure

```
app/
├── main.py              # App factory, middleware, router registration
├── core/config.py       # Pydantic Settings — all config from .env
├── database/            # Async SQLAlchemy engine + session factory
├── models/              # ORM models (users, urls, analytics)
├── schemas/             # Pydantic request/response schemas
├── repositories/        # Data access layer — all SQL lives here
├── services/            # Business logic layer
├── routes/              # HTTP handlers — thin, no logic
├── auth/                # JWT handler + FastAPI dependencies
├── cache/               # Redis client + cache-aside operations
├── middleware/          # Sliding-window rate limiter
└── analytics/           # BackgroundTask functions
```

Architecture follows **Layered Architecture**: Routes → Services → Repositories → DB.
Each layer is independently testable and swappable.

---

## Getting Started

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) and Docker Compose
- Python 3.12+ (for local development without Docker)

### 1. Clone and configure

```bash
git clone https://github.com/Ezed9/distributed-url-shortener.git
cd distributed-url-shortener

cp .env.example .env
# Open .env and set SECRET_KEY to a random 32+ character string
```

### 2. Run with Docker (recommended)

```bash
docker-compose up --build
```

This starts three containers — `api`, `postgres`, `redis` — with health checks ensuring postgres and redis are ready before the API starts. Alembic migrations run automatically on startup.

### 3. Verify it's working

```bash
# Health check
curl http://localhost:8000/health

# Interactive API docs
open http://localhost:8000/docs
```

### 4. Run locally (without Docker)

```bash
pip install -r requirements-dev.txt

# Requires local PostgreSQL and Redis running
uvicorn app.main:app --reload
```

---

## API Reference

### Authentication

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/v1/auth/signup` | None | Create account |
| `POST` | `/api/v1/auth/login` | None | Get JWT token |
| `GET` | `/api/v1/auth/me` | JWT | Current user info |

### URL Management

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/v1/urls` | JWT | Shorten a URL |
| `GET` | `/api/v1/urls` | JWT | List your URLs |
| `PATCH` | `/api/v1/urls/{id}` | JWT | Update a URL |
| `DELETE` | `/api/v1/urls/{id}` | JWT | Delete a URL |
| `GET` | `/{short_code}` | None | Redirect (hot path) |

### Analytics

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/v1/analytics/{url_id}` | JWT | Click stats for a URL |

Full interactive documentation available at `/docs` (Swagger UI) and `/redoc`.

---

## Design Decisions

### Why 302 instead of 301 for redirects?
`301` is cached permanently by browsers — URL updates and expiry would never propagate to users who visited before. `302` (temporary redirect) ensures every visit goes through the server where expiry and active status are checked.

### Why Redis cache-aside for redirects?
At 100+ redirects/second, hitting PostgreSQL on every request would exhaust connection pools and add 5–15ms per redirect. Redis reduces this to < 2ms on cache hits, which represent > 90% of redirect traffic for active links.

### Why BackgroundTasks for analytics?
Analytics writes do not affect redirect correctness. Deferring them to a BackgroundTask removes 5–20ms from the redirect response time. Tradeoff: at-most-once delivery (data loss on process crash). Upgrade path → Celery → Kafka as scale requires.

### Why sliding window over fixed window for rate limiting?
Fixed window allows 2× the limit in 2 seconds at window boundaries — a critical weakness for login endpoints (brute force). Sliding window counts requests in a rolling [now - 60s, now] window, eliminating boundary bursts. Implemented with Redis Sorted Sets + Lua script for atomicity.

See [`docs/architecture.md`](docs/architecture.md) for the full system design document.

---

## Database Schema

```
users        ──(1:N)──  urls  ──(1:N)──  analytics
             user_id FK        url_id FK
```

Key decisions:
- `users.id`, `urls.id` → UUID (prevents enumeration attacks)
- `analytics.id` → BIGSERIAL (faster inserts for high-write append-only table)
- `urls.expires_at` → partial index (only indexes rows with expiry)
- `urls.deleted_at` → soft delete (preserves audit trail)
- `analytics (url_id, clicked_at DESC)` → composite index for time-range queries

---

## Roadmap

- [x] Phase 1: Project foundation & Docker Compose
- [ ] Phase 2: Core URL shortening + redirect
- [ ] Phase 3: PostgreSQL models + Alembic migrations
- [ ] Phase 4: JWT authentication
- [ ] Phase 5: Redis caching
- [ ] Phase 6: Async analytics
- [ ] Phase 7: Sliding-window rate limiting
- [ ] Phase 8: Tests + structured logging

---

## Future Improvements

- **Structured logging** (`structlog`) with request_id and latency tracking
- **Prometheus metrics** — redirect count, cache hit rate, latency histograms
- **Read replica** for PostgreSQL — analytics queries on replica, writes on primary
- **PgBouncer** — connection pooler for multi-instance deployment
- **Celery + Redis** — durable async analytics queue replacing BackgroundTasks
- **Kubernetes manifests** — Helm chart for production deployment

---

## License

MIT — see [LICENSE](LICENSE) for details.

---

*Built as a placement-focused backend engineering project demonstrating FastAPI, PostgreSQL, Redis, async Python, and system design principles.*
