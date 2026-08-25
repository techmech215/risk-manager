from fastapi import FastAPI
from app.core.config import settings
from app.core.database import Base, engine
from app.core.logging import setup_logger
from app.core.exceptions import ServiceException, service_exception_handler
from app.api.router import api_router
import redis.asyncio as redis

setup_logger()

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Multi-Broker FastAPI Risk Manager and Trading Platform",
    debug=settings.DEBUG
)

redis_client = redis.from_url(
    "redis://localhost:6379/0",
    encoding="utf-8",
    decode_responses=True,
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

@app.get("/health")
def health():
    return {"status": "live"}

@app.get("/redis-test")
async def redis_test():
    await redis_client.set("test_key", "Redis is working!")
    value = await redis_client.get("test_key")

    return {
        "redis": value
    }
