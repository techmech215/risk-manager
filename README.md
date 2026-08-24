# Project Architecture & Directory Structure Guide

This document provides a comprehensive overview of the backend project architecture, directory structure, module responsibilities, and best practices.

---

## 📁 Directory Structure Overview

```text
project/
├── app/
│   ├── main.py                    # Application entry point (FastAPI instance)
│   │
│   ├── middleware/                # Custom HTTP middleware (logging, CORS, rate-limiting)
│   │
│   ├── core/                      # Global configurations, database sessions, and security
│   │   ├── config.py              # Environment variables & Pydantic Settings
│   │   ├── database.py            # SQLAlchemy engine, session maker, and base model
│   │   ├── security.py            # JWT token encoding/decoding, password hashing
│   │   ├── exceptions.py          # Custom exception handlers & error codes
│   │   └── logging.py             # Structured logging setup (JSON/Loguru/Stdlib)
│   │
│   ├── api/                       # API router aggregation & shared dependencies
│   │   ├── router.py              # Master API router aggregating module routers
│   │   └── dependencies.py        # Shared FastAPI dependencies (get_db, get_current_user)
│   │
│   ├── modules/                   # Domain-driven feature modules
│   │   ├── auth/                  # Authentication & Authorization domain
│   │   │   ├── router.py          # Endpoints: /login, /refresh, /logout
│   │   │   ├── schemas.py         # Pydantic models for request/response validation
│   │   │   ├── service.py         # Business logic layer for auth
│   │   │   ├── models.py          # SQLAlchemy ORM database models
│   │   │   └── repository.py      # Data access layer (CRUD queries)
│   │   │
│   │   ├── users/                 # User management domain
│   │   │   ├── router.py          # Endpoints: /users/, /users/me
│   │   │   ├── schemas.py         # Pydantic validation schemas
│   │   │   ├── service.py         # Business logic for user management
│   │   │   ├── models.py          # User ORM model
│   │   │   └── repository.py      # User data access layer
│   │   │
│   │   └── accounts/              # Trading/Broker account management domain
│   │       ├── router.py          # Endpoints: /accounts/
│   │       ├── schemas.py         # Pydantic schemas for accounts
│   │       ├── service.py         # Business logic for broker linkage
│   │       ├── models.py          # Account ORM model
│   │       └── repository.py      # Account data access layer
│   │
│   ├── integrations/              # External third-party API clients
│   │   ├── zerodha.py             # Zerodha Kite Connect API integration client
│   │   └── groww.py               # Groww API integration client
│   │
│   └── workers/                   # Background tasks and async schedulers
│       ├── tasks.py               # Celery / Dramatiq background task definitions
│       └── scheduler.py           # Periodic job scheduling (Celery Beat / APScheduler)
│
├── migrations/                    # Alembic database migration scripts
│   └── versions/                  # Individual migration revision scripts
│
├── tests/                         # Automated test suite (Pytest)
│   ├── unit/                      # Unit tests for services and helpers
│   ├── integration/               # Integration tests for DB and external APIs
│   └── api/                       # End-to-end API endpoint tests
│
├── pyproject.toml                 # Project metadata, dependencies, and tool configurations
├── Dockerfile                     # Containerization instructions for production
├── docker-compose.yml             # Local multi-container development orchestration
└── .env.example                   # Template for required environment variables
"""