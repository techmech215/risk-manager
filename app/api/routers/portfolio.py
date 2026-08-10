from fastapi import APIRouter, HTTPException, status
from app.services.kite_service import kite_manager

### Initialize router with appropriate path prefixes and documentation tags

router = APIRouter(prefix="/portfolio", tags=["Portfolio Portfolio Data"])

def get_authenticated_client():
    """Helper validator to fetch client and verify active session token existence."""
    kite = kite_manager.get_client()

    if not kite or not kite.access_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Session not initialized. Please hit /auth/login-url first."
        )   
    return kite

@router.get("/holdings", summary="Retrieve Long-Term Equity Holdings")
def get_holdings():
    """
    Fetches the portfolio of long-term equity delivery investments
    held securely within your demat account basket.
    """
    kite = get_authenticated_client()
    try:
        holdings_data = kite.holdings()
        return {
            "status": "Success",
            "count": len(holdings_data),
            "data": holdings_data
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to fetch holdings: {str(e)}"
        )

@router.get("/positions", summary="Retrieve Short-Term/Intraday Positions")
def get_positions():
    """
    Retrieves the portfolio list of short-to-medium term derivatives (F&O)
    and active intraday equity stocks split across 'day' and 'net' views.
    """
    kite = get_authenticated_client()
    try:
        positions_data = kite.positions()
        return {
            "status": "Success",
            "data": {
                "day": positions_data.get("day", []),
                "net": positions_data.get("net", [])
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to fetch positions: {str(e)}"
        )

@router.get("/holdings/auctions", summary="Retrieve Active Auction Instruments")
def get_holdings_auctions():
    """
    Retrieves the active list of auction trading instruments currently being held.
    This helps track stock settlement shortages available for bidding.
    """
    kite = get_authenticated_client()
    try:

        ### Note: In the pykiteconnect library underlying structure,

        # the endpoint is reached using the dedicated get_auction_instruments() function.

        auctions_data = kite.get_auction_instruments()
        return {
            "status": "Success",
            "count": len(auctions_data) if isinstance(auctions_data, list) else 0,
            "data": auctions_data
        }

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to fetch auction list: {str(e)}"
        )