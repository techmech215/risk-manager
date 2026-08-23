"""
User API endpoints router.
"""
from fastapi import APIRouter, Depends, HTTPException
from app.core.logging import logger
from app.core.security import get_current_user
from app.modules.users.models import User
from app.modules.users.service import user_service

router = APIRouter(prefix="/user", tags=["User Profile"])


@router.get("/profile", summary="Fetch Active Broker Profile")
def get_profile(current_user: User = Depends(get_current_user)):
    logger.info(f"Fetching active broker profile for user: {current_user.id}")
    try:
        data = user_service.get_broker_profile()
        return {"status": "Success", "data": data}
    except Exception as e:
        logger.error(f"Failed to retrieve profile: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
