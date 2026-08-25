"""
Main API router aggregating all application sub-routers under API_V1_STR.
"""
from fastapi import APIRouter
from app.core.config import settings
from app.api.routes.auth_router import router as auth_router
from app.api.routes.user_router import router as users_router

api_router = APIRouter(prefix=settings.API_V1_STR)

api_router.include_router(auth_router)
api_router.include_router(users_router)
