"""
Auth service layer handling authentication and JWT issuance logic.
"""
from datetime import datetime, timedelta, timezone
from typing import Dict, Any, Tuple
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.exceptions import InvalidOTPException, OTPExpiredException, ResendOTPException
from app.core.logging import logger
from app.core.security import create_jwt_token, decode_jwt_token
from app.integrations.otp.base import OTPService
from app.integrations.otp.twilio_otp_service import TwilioOTPService
from app.modules.auth.repository import auth_repository
from app.modules.users.models import User
from app.core.util.date_util import ensure_utc

DEFAULT_OTP = "1234"
otp_provider = TwilioOTPService()


class AuthService:
    def __init__(self, otp_provider: OTPService):
        self.otp_provider = otp_provider
        
    async def request_otp(self, mobile: str, db: AsyncSession) -> Tuple[User, str]:
        user = await auth_repository.get_user_by_mobile(mobile, db)
        if not user:
            user = await auth_repository.register_user(mobile, db)
        
        otp_code = DEFAULT_OTP
        
        await self.otp_provider.send_otp(
            phone=mobile,
            otp=otp_code,
        )
        expires_at = datetime.now(timezone.utc) + timedelta(minutes=1)
        await auth_repository.set_otp(
            user_id=user.id,
            otp_code=otp_code,
            otp_expires_at=expires_at,
            db=db,
        )
        
        return user, otp_code
    
    async def resend_otp(self, mobile: str, db: AsyncSession) -> Tuple[User, str]:
        user = await auth_repository.get_user_by_mobile(mobile, db)
        if not user:
            logger.warning(f"Invalid OTP resend request, mobile: {mobile}")
            raise ResendOTPException()
        
        otp_code = DEFAULT_OTP
        
        await self.otp_provider.send_otp(
            phone=mobile,
            otp=otp_code,
        )
        expires_at = datetime.now(timezone.utc) + timedelta(minutes=1)
        await auth_repository.set_otp(
            user_id=user.id,
            otp_code=otp_code,
            otp_expires_at=expires_at,
            db=db,
        )
        
        return user, otp_code

    async def verify_otp(self, mobile: str, otp: str, db: AsyncSession) -> Tuple[str, str]:
        
        user = await auth_repository.validate_otp(
            mobile=mobile,
            otp_code=otp,
            db=db,
        )

        if not user:
            logger.warning(f"Invalid OTP attempt for mobile: {mobile}")
            raise InvalidOTPException()

        if not user.otp_expires_at:
            logger.warning(f"Expired OTP attempt for mobile: {mobile}")
            raise InvalidOTPException()

        if ensure_utc(user.otp_expires_at) <= datetime.now(timezone.utc):
            logger.warning(f"Expired OTP attempt for mobile: {mobile}")
            raise OTPExpiredException()

        # OTP is valid — consume it
        await auth_repository.clear_otp(
            user_id=user.id,
            db=db,
        )
    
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

auth_service = AuthService(otp_provider=otp_provider)
