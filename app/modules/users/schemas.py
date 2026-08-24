"""
Pydantic schemas for Users module.
"""
from typing import Optional, Dict, Any
from pydantic import BaseModel, ConfigDict


class UserResponse(BaseModel):
    id: int
    mobile: Optional[str] = None
    otp_code: Optional[str] = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class UserProfileResponse(BaseModel):
    status: str
    data: Dict[str, Any]
