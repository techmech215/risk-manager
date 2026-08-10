# app/api/routers/auth.py
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from app.services.kite_service import kite_manager

router = APIRouter(prefix="/auth", tags=["Authentication"])

class TokenRequest(BaseModel):
    request_token: str

@router.get("/login-url")
def get_login_url():
    """Get the URL to redirect the user to for authentication."""
    kite = kite_manager.get_client()
    raw_url = kite.login_url()
    
    if "v=3" not in raw_url:
        corrected_url = raw_url.replace("login?", "login?v=3&")
    else:
        corrected_url = raw_url
    return {"login_url": corrected_url}

# ==================== AUTOMATED CALLBACK & STORAGE ====================
@router.get("/")
def kite_callback(
    status: Optional[str] = Query(None),
    request_token: Optional[str] = Query(None),
    action: Optional[str] = Query(None),
    type: Optional[str] = Query(None)
):
    """
    Catches the automated redirect, exchanges the token, and initializes the session.
    Maps exactly to: http://localhost:8000/auth/
    """
    if status == "success" and request_token:
        try:
            # 1. Exchange the request_token for an access_token instantly
            data = kite_manager.generate_session(request_token)
            access_token = data["access_token"]
            
            # 2. Persist the access token globally inside your manager singleton instance
            # (Note: See Step 2 to implement the persist_access_token method in your service)
            kite_manager.persist_access_token(access_token)
            
            return {
                "status": "Automation Successful",
                "message": "Access token generated and saved for the next 24 hours!",
                "access_token": access_token,
                "try_next": "You can now call GET /user/margins or POST /orders/place directly!"
            }
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Token exchange failed: {str(e)}")
    
    raise HTTPException(
        status_code=400, 
        detail=f"Authentication failed or incomplete. Status: {status}"
    )
# ====================================================================

@router.post("/generate-session")
def generate_session(payload: TokenRequest):
    """Submit the request_token received from the login redirect."""
    try:
        data = kite_manager.generate_session(payload.request_token)
        return {
            "message": "Authentication successful", 
            "access_token": data["access_token"]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
