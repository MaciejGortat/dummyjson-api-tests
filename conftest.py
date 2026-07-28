import logging
import pytest
import requests

logger = logging.getLogger(__name__)

def log_details(response, *args, **kwargs):
    req = response.request
    logger.info(f"---> {req.method} {req.url}")
    if req.body:
        logger.info(f"Request Payload: {req.body}")
    logger.info(f"<--- Status: {response.status_code}")
    logger.info(f"Response Body: {response.text}")

@pytest.fixture(scope="session")
def base_url():
    return "https://dummyjson.com"

@pytest.fixture(scope="session")
def api_client():
    session = requests.Session()
    session.hooks["response"].append(log_details)
    session.headers.update({
        "Content-Type": "application/json",
        "Accept": "application/json"
    })
    yield session
    session.close()

@pytest.fixture
def auth_headers(api_client, base_url):
    response = api_client.post(
        f"{base_url}/auth/login",
        json={"username": "emilys", "password": "emilyspass"}
    )
    assert response.status_code == 200
    token = response.json()["accessToken"]
    return {"Authorization": f"Bearer {token}"}
