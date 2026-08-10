from fastapi import FastAPI
from app.core.config import settings
from app.api.routers import auth, user, portfolio

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="FastAPI wrapper for Zerodha KiteConnect Personal API"
)

# Register routers
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(portfolio.router)

@app.get("/")
def root():
    return {"message": "Welcome to the KiteConnect API. Visit /docs for the Swagger UI."}