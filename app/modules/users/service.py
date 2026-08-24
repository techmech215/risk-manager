"""
User business logic service layer.
"""
from typing import Dict, Any
from app.modules.users.repository import user_repository


class UserService:
    def get_user_profile(self) -> Dict[str, Any]:
        return user_repository.get_user_profile()
    
user_service = UserService()
