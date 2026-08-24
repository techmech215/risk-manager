"""
User database repository module.
"""
from typing import Any, Dict, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.users.models import User


class UserRepository:
    async def get_by_id(self, user_id: int, db: AsyncSession) -> Optional[User]:
        stmt = select(User).where(User.id == user_id)
        result = await db.execute(stmt)
        return result.scalar_one_or_none()
    
    def get_user_profile(self) -> Dict[str, Any]:
        return {
            "user_id": "ZER1234!!",
            "user_name": "John Doe",
            "email": "john.doe@example.com",
            "broker": "Zerodha",
        }


user_repository = UserRepository()
