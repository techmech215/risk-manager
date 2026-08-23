"""
Auth repository pattern for database operations.
"""
from typing import Optional
from sqlalchemy import select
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


auth_repository = AuthRepository()
