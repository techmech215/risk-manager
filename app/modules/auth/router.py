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




# @router.get("/login-url", summary="Get Broker OAuth Login URL")
# def get_login_url():
#     return {"login_url": auth_service.get_login_url()}


# @router.get("/callback", summary="Broker OAuth Callback Redirect")
# def broker_callback(
#     status_param: Optional[str] = Query(None, alias="status"),
#     request_token: Optional[str] = Query(None),
# ):
#     if status_param == "success" and request_token:
#         data = auth_service.generate_broker_session(request_token)
#         return {"status": "Success", "data": data}
#     raise HTTPException(status_code=400, detail="OAuth failure")


# @router.get("/me", response_model=UserRead)
# async def get_current_user_profile(
#     current_user: User = Depends(get_current_user),
# ) -> Any:
#     return current_user

# @router.post("/generate-session", summary="Generate Broker Session Token")
# def generate_session(payload: BrokerTokenRequest):
#     data = auth_service.generate_broker_session(payload.request_token)
#     return {"status": "Success", "data": data}
