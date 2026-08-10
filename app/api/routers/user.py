# app/api/routers/user.py
from fastapi import APIRouter, HTTPException
from app.services.kite_service import kite_manager

router = APIRouter(prefix="/user", tags=["User Info"])

@router.get("/profile")
def get_profile():
    """Fetch profile data using the automatically managed daily session token."""
    kite = kite_manager.get_client()
    
    if not kite.access_token:
        raise HTTPException(
            status_code=401, 
            detail="Session not initialized. Please hit /auth/login-url first."
        )
        
    try:
        # Pull profile records directly from Zerodha APIs
        profile_data = kite.profile()
        return {
            "status": "Success",
            "user_name": profile_data.get("user_name"),
            "email": profile_data.get("email"),
            "broker": profile_data.get("broker"),
            "full_profile": profile_data
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
