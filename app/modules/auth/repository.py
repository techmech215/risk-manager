"""
Auth repository pattern for database operations.
"""
from datetime import datetime
from typing import Optional
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.logging import logger
from app.modules.users.models import User


class AuthRepository:
    async def get_user_by_mobile(self, mobile: str, db: AsyncSession) -> Optional[User]:
        stmt = select(User).where(User.mobile == mobile)
        result = await db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_user_by_id(self, user_id: int, db: AsyncSession) -> Optional[User]:
        stmt = select(User).where(User.id == user_id)
        result = await db.execute(stmt)
        return result.scalar_one_or_none()

    async def register_user(self, mobile: str, db: AsyncSession) -> User:
        logger.info(f"Auto-registering new user with mobile: {mobile}")
        new_user = User(mobile=mobile, is_active=True)
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
        return new_user

    async def set_otp(self, user_id: int, otp_code: str, otp_expires_at: datetime, db: AsyncSession) -> Optional[User]:
        logger.info(f"Setting otp code: {otp_code}")
        stmt = (
            update(User)
            .where(User.id == user_id)
            .values(
                otp_code=otp_code,
                otp_expires_at=otp_expires_at,
            )
            .returning(User)
        )

        result = await db.execute(stmt)
        await db.commit()
        return result.scalar_one_or_none()
    
    async def validate_otp(
        self,
        mobile: str,
        otp_code: str,
        db: AsyncSession,
    ) -> Optional[User]:
        logger.info(f"Validating otp code: {otp_code}")
        stmt = select(User).where(
            User.mobile == mobile,
            User.otp_code == otp_code,
        )

        result = await db.execute(stmt)

        return result.scalar_one_or_none()

    async def clear_otp(
        self,
        user_id: int,
        db: AsyncSession,
    ) -> None:
        logger.info(f"Cleaning otp code")
        user = await self.get_user_by_id(user_id, db)

        if user:
            user.otp_code = None
            user.otp_expires_at = None

            await db.commit()


auth_repository = AuthRepository()
