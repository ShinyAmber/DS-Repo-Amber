import asyncio

import pytest
import pytest_asyncio
from asgi_lifespan import LifespanManager
from fastapi import status
from httpx import ASGITransport, AsyncClient

from fastapi_project.testing.post_app import app


@pytest_asyncio.fixture(loop_scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(loop_scope="session")
async def test_client():
    async with LifespanManager(app):
        async with AsyncClient(
            transport=ASGITransport(app), base_url="http://test"
        ) as test_client:
            yield test_client


@pytest.mark.asyncio(loop_scope="session")
class TestCreatePerson:
    # invalid payload
    async def test_invalid(self, test_client: AsyncClient):
        payload = {"first_name": "John", "last_name": "Doe"}
        response = await test_client.post("/people", json=payload)

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    # valid payload
    async def test_valid(self, test_client: AsyncClient):
        payload = {"first_name": "John", "last_name": "Doe", "age": 50}
        response = await test_client.post("/people", json=payload)

        assert response.status_code == status.HTTP_201_CREATED

        json = response.json()
        assert json == payload
