"""
Auth service layer handling authentication and JWT issuance logic.
"""
from datetime import timedelta
from typing import Dict, Any, Tuple
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.logging import logger
from app.core.security import create_jwt_token, decode_jwt_token
from app.integrations.zerodha import zerodha_broker
from app.modules.auth.repository import auth_repository
from app.modules.users.models import User

DEFAULT_OTP = "1234"


class AuthService:
    async def request_otp(self, mobile: str, db: AsyncSession) -> Tuple[User, str]:
        user = await auth_repository.get_user_by_mobile(mobile, db)
        if not user:
            print("sending ottp ========")
            user = await auth_repository.register_user(mobile, db)
        return user, DEFAULT_OTP

    async def verify_otp(self, mobile: str, otp: str, db: AsyncSession) -> Tuple[str, str]:
        if otp != DEFAULT_OTP:
            logger.warning(f"Invalid OTP attempt for mobile: {mobile}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid OTP provided.",
            )

        user = await auth_repository.get_user_by_mobile(mobile, db)
        if not user:
            user = await auth_repository.register_user(mobile, db)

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

        return access_token, refresh_token

    async def refresh_tokens(self, refresh_token_str: str, db: AsyncSession) -> Tuple[str, str]:
        decoded = decode_jwt_token(refresh_token_str)
        if decoded.get("token_type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token.",
            )

        user_id = int(decoded.get("sub"))
        user = await auth_repository.get_user_by_id(user_id, db)
        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User account inactive or not found.",
            )

        access_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        refresh_expires = timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

        new_access = create_jwt_token(str(user.id), access_expires, "access")
        new_refresh = create_jwt_token(str(user.id), refresh_expires, "refresh")
        return new_access, new_refresh

    def get_login_url(self) -> str:
        return zerodha_broker.generate_login_url()

    def generate_broker_session(self, request_token: str) -> Dict[str, Any]:
        return zerodha_broker.authenticate(request_token)


auth_service = AuthService()
