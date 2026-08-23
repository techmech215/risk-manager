from datetime import timedelta
from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.database import get_db_session
from app.core.logger import logger
from app.core.security import (
    create_jwt_token,
    decode_jwt_token,
    get_current_user,
)
from app.models.models import User
from app.services.broker_factory import BrokerFactory

DEFAULT_OTP = "1234"

router = APIRouter(prefix="/auth", tags=["Authentication"])


class LoginRequest(BaseModel):
    mobile: str


class VerifyOtpRequest(BaseModel):
    mobile: str
    otp: str


class MessageResponse(BaseModel):
    message: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class UserRead(BaseModel):
    id: int
    mobile: Optional[str] = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class BrokerTokenRequest(BaseModel):
    request_token: str


async def register_user(mobile: str, db: AsyncSession) -> User:
    """Creates a user record in users table if mobile number is not found."""
    logger.info(f"Auto-registering new user with mobile: {mobile}")
    new_user = User(mobile=mobile, is_active=True)
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user


@router.post("/login", response_model=MessageResponse)
async def login(
    payload: LoginRequest,
    db: AsyncSession = Depends(get_db_session),
) -> Any:
    """Step 1: Check mobile number; if not found, register user, then send OTP."""
    logger.info(f"OTP request initiated for mobile: {payload.mobile}")

    stmt = select(User).where(User.mobile == payload.mobile)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if user:
        logger.info(f"Existing user found for mobile: {payload.mobile}")
    else:
        logger.info(f"New mobile number detected. Creating new user record for: {payload.mobile}")
        user = await register_user(mobile=payload.mobile, db=db)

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

    if payload.otp != DEFAULT_OTP:
        logger.warning(f"Invalid OTP attempt for mobile: {payload.mobile}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid OTP provided.",
        )

    stmt = select(User).where(User.mobile == payload.mobile)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if not user:
        user = await register_user(mobile=payload.mobile, db=db)

    logger.info(f"Issuing session tokens for user ID: {user.id}")

    access_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    refresh_expires = timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    access_token = create_jwt_token(
        subject=str(user.id),
        expires_delta=access_expires,
        token_type="access",
    )
    refresh_token = create_jwt_token(
        subject=str(user.id),
        expires_delta=refresh_expires,
        token_type="refresh",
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
    decoded = decode_jwt_token(payload.refresh_token)
    if decoded.get("token_type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token.",
        )

    user_id = int(decoded.get("sub"))
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User account inactive or not found.",
        )

    access_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    refresh_expires = timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    return TokenResponse(
        access_token=create_jwt_token(str(user.id), access_expires, "access"),
        refresh_token=create_jwt_token(str(user.id), refresh_expires, "refresh"),
        token_type="bearer",
    )


@router.get("/me", response_model=UserRead)
async def get_current_user_profile(
    current_user: User = Depends(get_current_user),
) -> Any:
    return current_user


@router.get("/login-url", summary="Get Broker OAuth Login URL")
def get_login_url():
    broker = BrokerFactory.get_broker()
    return {"login_url": broker.generate_login_url()}


@router.get("/callback", summary="Broker OAuth Callback Redirect")
def broker_callback(
    status_param: Optional[str] = Query(None, alias="status"),
    request_token: Optional[str] = Query(None),
):
    if status_param == "success" and request_token:
        broker = BrokerFactory.get_broker()
        return {"status": "Success", "data": broker.authenticate(request_token)}
    raise HTTPException(status_code=400, detail="OAuth failure")


@router.post("/generate-session", summary="Generate Broker Session Token")
def generate_session(payload: BrokerTokenRequest):
    broker = BrokerFactory.get_broker()
    return {"status": "Success", "data": broker.authenticate(payload.request_token)}