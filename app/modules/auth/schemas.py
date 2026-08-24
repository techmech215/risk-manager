"""
Pydantic schemas for Auth module.
"""
from typing import Optional
from pydantic import BaseModel, ConfigDict


class LoginRequest(BaseModel):
    mobile: str


class VerifyOtpRequest(BaseModel):
    mobile: str
    otp: str


class MessageResponse(BaseModel):
    message: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class UserRead(BaseModel):
    id: int
    mobile: Optional[str] = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class BrokerTokenRequest(BaseModel):
    request_token: str
