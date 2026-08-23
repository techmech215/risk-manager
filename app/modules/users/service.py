"""
User business logic service layer.
"""
from typing import Dict, Any
from app.integrations.zerodha import zerodha_broker


class UserService:
    def get_broker_profile(self) -> Dict[str, Any]:
        return zerodha_broker.get_user_profile()


user_service = UserService()
