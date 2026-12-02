import asyncio

import pytest
import pytest_asyncio
from asgi_lifespan import LifespanManager
from fastapi import status
from httpx import ASGITransport, AsyncClient

from fastapi_project.testing.app import app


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
async def test_hello_world(test_client: AsyncClient):
    response = await test_client.get("/")

    assert response.status_code == status.HTTP_200_OK

    json = response.json()
    assert json == {"hello": "world"}



