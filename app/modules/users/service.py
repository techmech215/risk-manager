"""
User business logic service layer.
"""
from typing import Dict, Any
from app.integrations.zerodha import zerodha_broker


class UserService:
    def get_broker_profile(self) -> Dict[str, Any]:
        return zerodha_broker.get_user_profile()

    def get_login_url(self) -> str:
        return zerodha_broker.generate_login_url()

    def generate_broker_session(self, request_token: str) -> Dict[str, Any]:
        return zerodha_broker.authenticate(request_token)
user_service = UserService()
