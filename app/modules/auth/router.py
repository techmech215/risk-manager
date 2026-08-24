"""
Auth API endpoints router.
"""
from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db_session
from app.core.logging import logger
from app.core.security import get_current_user
from app.modules.auth.schemas import (
    BrokerTokenRequest,
    LoginRequest,
    MessageResponse,
    RefreshTokenRequest,
    TokenResponse,
    UserRead,
    VerifyOtpRequest,
)
from app.modules.auth.service import DEFAULT_OTP, auth_service
from app.modules.users.models import User

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=MessageResponse)
async def login(
    payload: LoginRequest,
    db: AsyncSession = Depends(get_db_session),
) -> Any:
    """Step 1: Check mobile number; if not found, register user, then send OTP."""
    logger.info(f"OTP request initiated for mobile: {payload.mobile}")
    await auth_service.request_otp(payload.mobile, db)
    return MessageResponse(
        message=f"OTP sent successfully to {payload.mobile}. Default OTP is {DEFAULT_OTP}"
    )

@router.post("/resend-otp", response_model=MessageResponse)
async def resend_otp(
    payload: LoginRequest,
    db: AsyncSession = Depends(get_db_session),
) -> Any:
    """Step 1: Check mobile number; if not found, register user, then send OTP."""
    logger.info(f"OTP request initiated for mobile: {payload.mobile}")
    await auth_service.resend_otp(payload.mobile, db)
    return MessageResponse(
        message=f"OTP sent successfully to {payload.mobile}. Default OTP is {DEFAULT_OTP}"
    )


@router.post("/verify-otp", response_model=TokenResponse)
async def verify_otp(
    payload: VerifyOtpRequest,
    db: AsyncSession = Depends(get_db_session),
) -> Any:
    """Step 2: Verify OTP and issue access/refresh JWT tokens."""
    logger.info(f"OTP verification attempt for mobile: {payload.mobile}")
    access_token, refresh_token = await auth_service.verify_otp(
        payload.mobile, payload.otp, db
    )
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_tokens(
    payload: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db_session),
) -> Any:
    access_token, refresh_token = await auth_service.refresh_tokens(
        payload.refresh_token, db
    )
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
    )
