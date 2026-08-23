from abc import ABC, abstractmethod
from typing import Any, Dict, List


class BaseBroker(ABC):
    @abstractmethod
    def generate_login_url(self) -> str:
        pass

    @abstractmethod
    def authenticate(self, request_token: str) -> Dict[str, Any]:
        pass

    @abstractmethod
    def get_user_profile(self) -> Dict[str, Any]:
        pass

    @abstractmethod
    def get_holdings(self) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def get_positions(self) -> Dict[str, Any]:
        pass


class ZerodhaBroker(BaseBroker):
    def generate_login_url(self) -> str:
        return "https://kite.zerodha.com/connect/login?v=3&api_key=mock_api_key"

    def authenticate(self, request_token: str) -> Dict[str, Any]:
        return {
            "access_token": "mock_zerodha_access_token",
            "public_token": "mock_public_token",
            "user_id": "ZER1234",
        }

    def get_user_profile(self) -> Dict[str, Any]:
        return {
            "user_id": "ZER1234",
            "user_name": "John Doe",
            "email": "john.doe@example.com",
            "broker": "Zerodha",
        }

    def get_holdings(self) -> List[Dict[str, Any]]:
        return [
            {"tradingsymbol": "INFY", "quantity": 10, "average_price": 1450.00},
            {"tradingsymbol": "TCS", "quantity": 5, "average_price": 3200.00},
        ]

    def get_positions(self) -> Dict[str, Any]:
        return {
            "net": [
                {"tradingsymbol": "NIFTY24AUGFUT", "quantity": 50, "pnl": 1250.00}
            ],
            "day": [],
        }