from fastapi import APIRouter, Depends, HTTPException
from app.core.logger import logger
from app.core.security import get_current_user
from app.models.models import User
from app.services.broker_factory import BrokerFactory

router = APIRouter(prefix="/user", tags=["User Profile"])


@router.get("/profile", summary="Fetch Active Broker Profile")
def get_profile(current_user: User = Depends(get_current_user)):
    logger.info(f"Fetching active broker profile for user: {current_user.id}")
    try:
        broker = BrokerFactory.get_broker()
        return {"status": "Success", "data": broker.get_user_profile()}
    except Exception as e:
        logger.error(f"Failed to retrieve profile: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))