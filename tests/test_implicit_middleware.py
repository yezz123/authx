from datetime import timedelta
from unittest.mock import Mock, patch

import pytest
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient
from starlette.datastructures import URL

from authx import AuthX, AuthXConfig


@pytest.fixture
def app():
    return FastAPI()


@pytest.fixture
def authx():
    config = AuthXConfig(
        JWT_IMPLICIT_REFRESH_ROUTE_EXCLUDE=["/excluded"],
        JWT_IMPLICIT_REFRESH_ROUTE_INCLUDE=["/included"],
        JWT_IMPLICIT_REFRESH_METHOD_EXCLUDE=["POST"],
        JWT_IMPLICIT_REFRESH_METHOD_INCLUDE=["GET"],
        JWT_TOKEN_LOCATION=["cookies"],
        JWT_IMPLICIT_REFRESH_DELTATIME=300,
    )
    return AuthX(config=config)


@pytest.fixture
def client(app):
    return TestClient(app)


def make_request(path: str, method: str = "PUT") -> Request:
    return Request(
        {
            "type": "http",
            "method": method,
            "scheme": "http",
            "server": ("example.com", 80),
            "path": path,
            "query_string": b"",
            "headers": [(b"host", b"example.com")],
        }
    )


@pytest.mark.parametrize(
    ("path", "method", "enabled"),
    [
        ("/excluded", "PUT", False),
        ("/included", "PUT", True),
        ("/included", "POST", True),
        ("/other", "POST", False),
        ("/other", "PUT", True),
    ],
)
def test_implicit_refresh_enabled_for_request(authx, path, method, enabled):
    assert authx._implicit_refresh_enabled_for_request(make_request(path, method)) is enabled


@pytest.mark.parametrize(
    ("path", "method", "misread"),
    [("/excluded", "PUT", "/other"), ("/other", "POST", "/included")],
)
def test_host_header_cannot_change_implicit_refresh(authx, path, method, misread):
    # With the Host header "example.com/other?", Starlette before 1.0.1 reads the
    # path of the URL as /other. Newer versions do not, so this sets the URL.
    request = make_request(path, method)
    request._url = URL(f"http://example.com{misread}?{path}")
    assert request.url.path == misread

    assert not authx._implicit_refresh_enabled_for_request(request)


@pytest.mark.asyncio
async def test_implicit_refresh_middleware_with_refresh_once(authx, app):
    @app.get("/test")
    async def test_route():
        return {"message": "success"}

    async def call_next(request):
        response = await app(request)
        return response

    @app.middleware("http")
    async def mock_middleware(request: Request, call_next):
        response = await authx.implicit_refresh_middleware(request, call_next)
        return response

    client = TestClient(app)

    mock_token = Mock()
    mock_payload = Mock(time_until_expiry=timedelta(seconds=100), sub="user123", extra_dict={})

    with (
        patch.object(authx, "_get_token_from_request", return_value=mock_token),
        patch.object(authx, "verify_token", return_value=mock_payload),
        patch.object(authx, "create_access_token", return_value="new_token"),
        patch.object(authx, "set_access_cookies"),
        patch.object(authx, "_implicit_refresh_enabled_for_request", return_value=True),
    ):
        response = client.get("/test")
        assert response.status_code == 200
        assert response.json() == {"message": "success"}


@pytest.mark.asyncio
async def test_implicit_refresh_middleware_with_refresh(authx, app):
    @app.get("/test")
    async def test_route():
        return {"message": "success"}

    async def call_next(request):
        response = await app(request)
        return response

    app.middleware("http")(authx.implicit_refresh_middleware)
    client = TestClient(app)

    mock_token = Mock()
    mock_payload = Mock(time_until_expiry=timedelta(seconds=100), sub="user123", extra_dict={})

    with (
        patch.object(authx, "_get_token_from_request", return_value=mock_token),
        patch.object(authx, "verify_token", return_value=mock_payload),
        patch.object(authx, "create_access_token", return_value="new_token"),
        patch.object(authx, "set_access_cookies"),
    ):
        response = client.get("/test")
        assert response.status_code == 200
        assert response.json() == {"message": "success"}


@pytest.mark.asyncio
async def test_implicit_refresh_middleware_no_refresh_needed(authx, app):
    @app.get("/test")
    async def test_route():
        return {"message": "success"}

    async def call_next(request):
        response = await app(request)
        return response

    app.middleware("http")(authx.implicit_refresh_middleware)
    client = TestClient(app)

    mock_token = Mock()
    mock_payload = Mock(time_until_expiry=timedelta(seconds=1000), sub="user123", extra_dict={})

    with (
        patch.object(authx, "_get_token_from_request", return_value=mock_token),
        patch.object(authx, "verify_token", return_value=mock_payload),
        patch.object(authx, "create_access_token") as mock_create_token,
        patch.object(authx, "set_access_cookies") as mock_set_cookies,
    ):
        response = client.get("/test")
        assert response.status_code == 200
        assert response.json() == {"message": "success"}
        mock_create_token.assert_not_called()
        mock_set_cookies.assert_not_called()


@pytest.mark.asyncio
async def test_implicit_refresh_middleware_excluded_route(authx, app):
    @app.get("/excluded")
    async def excluded_route():
        return {"message": "excluded"}

    async def call_next(request):
        response = await app(request)
        return response

    app.middleware("http")(authx.implicit_refresh_middleware)
    client = TestClient(app)

    with patch.object(authx, "_get_token_from_request") as mock_get_token:
        response = client.get("/excluded")
        assert response.status_code == 200
        assert response.json() == {"message": "excluded"}
        mock_get_token.assert_not_called()


@pytest.mark.asyncio
async def test_implicit_refresh_middleware_excluded_method(authx, app):
    @app.post("/test")
    async def test_route():
        return {"message": "post"}

    async def call_next(request):
        response = await app(request)
        return response

    app.middleware("http")(authx.implicit_refresh_middleware)
    client = TestClient(app)

    with patch.object(authx, "_get_token_from_request") as mock_get_token:
        response = client.post("/test")
        assert response.status_code == 200
        assert response.json() == {"message": "post"}
        mock_get_token.assert_not_called()
