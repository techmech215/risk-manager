import os
import pytest
from app.core.config import settings
from app.models.models import User

pytestmark = pytest.mark.asyncio


async def test_login_existing_user(client, db_session):
    # Pre-populate user[cite: 15]
    user = User(mobile="9998887770", is_active=True)
    db_session.add(user)
    await db_session.commit()

    response = await client.post(
        "/api/v1/auth/login",
        json={"username": "9998887770", "otp": "1234"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["access_token"] == "1234"
    assert data["refresh_token"] == "1234"


async def test_login_new_user_auto_register(client):
    response = await client.post(
        "/api/v1/auth/login",
        json={"username": "1112223334", "otp": "1234"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["access_token"] != "1234"


async def test_logger_file_generated():
    assert os.path.exists(settings.LOGGER_PATH)