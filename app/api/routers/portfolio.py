from fastapi import APIRouter, Depends, HTTPException, status
from app.core.logger import logger
from app.core.security import get_current_user
from app.models.models import User
from app.services.broker_factory import BrokerFactory

router = APIRouter(prefix="/portfolio", tags=["Portfolio"])


@router.get("/holdings", summary="Retrieve Equity Holdings")
def get_holdings(current_user: User = Depends(get_current_user)):
    logger.info(f"Fetching holdings for user: {current_user.id}")
    try:
        broker = BrokerFactory.get_broker()
        holdings = broker.get_holdings()
        return {"status": "Success", "count": len(holdings), "data": holdings}
    except Exception as e:
        logger.error(f"Error fetching holdings: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/positions", summary="Retrieve Trading Positions")
def get_positions(current_user: User = Depends(get_current_user)):
    logger.info(f"Fetching positions for user: {current_user.id}")
    try:
        broker = BrokerFactory.get_broker()
        return {"status": "Success", "data": broker.get_positions()}
    except Exception as e:
        logger.error(f"Error fetching positions: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))