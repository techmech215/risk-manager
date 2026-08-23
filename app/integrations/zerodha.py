"""
Zerodha broker integration client & portfolio routes.
"""
import os
from typing import Any, Dict, List, Optional
from dotenv import load_dotenv
from fastapi import APIRouter, Depends, HTTPException, status
from kiteconnect import KiteConnect

from app.core.config import settings
from app.core.logging import logger
from app.core.security import get_current_user
from app.modules.users.models import User

TOKEN_FILE = "kite_access_token.txt"
load_dotenv()


class ZerodhaBroker:
    def __init__(self):
        self.api_key = settings.KITE_API_KEY.get_secret_value() if settings.KITE_API_KEY else None
        self.api_secret = settings.KITE_API_SECRET.get_secret_value() if settings.KITE_API_SECRET else None
        self._client: Optional[KiteConnect] = None

    def get_client(self) -> Optional[KiteConnect]:
        if not self._client and self.api_key:
            self._client = KiteConnect(api_key=self.api_key)
            if os.path.exists(TOKEN_FILE):
                with open(TOKEN_FILE, "r") as f:
                    cached_token = f.read().strip()
                    if cached_token:
                        self._client.set_access_token(cached_token)
        return self._client

    def generate_login_url(self) -> str:
        client = self.get_client()
        if client:
            raw_url = client.login_url()
            return raw_url if "v=3" in raw_url else raw_url.replace("login?", "login?v=3&")
        return "https://kite.zerodha.com/connect/login?v=3&api_key=mock_api_key"

    def authenticate(self, request_token: str) -> Dict[str, Any]:
        client = self.get_client()
        if client and self.api_secret:
            data = client.generate_session(request_token, api_secret=self.api_secret)
            access_token = data.get("access_token")
            if access_token:
                with open(TOKEN_FILE, "w") as f:
                    f.write(access_token)
            return data
        return {
            "access_token": "mock_zerodha_access_token",
            "public_token": "mock_public_token",
            "user_id": "ZER1234",
        }

    def get_user_profile(self) -> Dict[str, Any]:
        client = self.get_client()
        if client and getattr(client, "access_token", None):
            return client.profile()
        return {
            "user_id": "ZER1234",
            "user_name": "John Doe",
            "email": "john.doe@example.com",
            "broker": "Zerodha",
        }

    def get_holdings(self) -> List[Dict[str, Any]]:
        client = self.get_client()
        if client and getattr(client, "access_token", None):
            return client.holdings()
        return [
            {"tradingsymbol": "INFY", "quantity": 10, "average_price": 1450.00},
            {"tradingsymbol": "TCS", "quantity": 5, "average_price": 3200.00},
        ]

    def get_positions(self) -> Dict[str, Any]:
        client = self.get_client()
        if client and getattr(client, "access_token", None):
            return client.positions()
        return {
            "net": [
                {"tradingsymbol": "NIFTY24AUGFUT", "quantity": 50, "pnl": 1250.00}
            ],
            "day": [],
        }


zerodha_broker = ZerodhaBroker()

# Router for Portfolio endpoints
router = APIRouter(prefix="/portfolio", tags=["Portfolio"])


@router.get("/holdings", summary="Retrieve Equity Holdings")
def get_holdings(current_user: User = Depends(get_current_user)):
    logger.info(f"Fetching holdings for user: {current_user.id}")
    try:
        holdings = zerodha_broker.get_holdings()
        return {"status": "Success", "count": len(holdings), "data": holdings}
    except Exception as e:
        logger.error(f"Error fetching holdings: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/positions", summary="Retrieve Trading Positions")
def get_positions(current_user: User = Depends(get_current_user)):
    logger.info(f"Fetching positions for user: {current_user.id}")
    try:
        return {"status": "Success", "data": zerodha_broker.get_positions()}
    except Exception as e:
        logger.error(f"Error fetching positions: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
