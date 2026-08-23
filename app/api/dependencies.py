"""
Shared API dependencies for FastAPI endpoint resolution.
"""
from app.core.database import get_db_session
from app.core.security import get_current_user

__all__ = ["get_db_session", "get_current_user"]
