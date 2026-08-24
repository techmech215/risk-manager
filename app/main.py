from fastapi import FastAPI
from app.core.config import settings
from app.core.database import Base, engine
from app.core.logging import setup_logger
from app.core.exceptions import ServiceException, service_exception_handler
from app.api.router import api_router

setup_logger()

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Multi-Broker FastAPI Risk Manager and Trading Platform",
    debug=settings.DEBUG
)

app.add_exception_handler(ServiceException, service_exception_handler)

# Include central API router (prefix=/api/v1)
app.include_router(api_router)


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/")
def root():
    return {"message": "Welcome to Multi-Broker FastAPI Platform. Visit /docs for Swagger UI."}
