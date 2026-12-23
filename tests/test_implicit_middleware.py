from datetime import timedelta
from unittest.mock import Mock, patch

import pytest
from fastapi import Depends, FastAPI, Request, Response
from fastapi.testclient import TestClient
from starlette.datastructures import URL

from authx import AuthX, AuthXConfig
from authx._internal._session import InMemorySessionStore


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


def make_refreshing_app(**config) -> tuple[AuthX, FastAPI]:
    """Create an app whose access tokens are always close enough to expiry to be refreshed."""
    auth = AuthX(
        config=AuthXConfig(
            JWT_SECRET_KEY="secret",
            JWT_TOKEN_LOCATION=["cookies"],
            JWT_COOKIE_CSRF_PROTECT=False,
            JWT_COOKIE_SECURE=False,
            JWT_ACCESS_TOKEN_EXPIRES=timedelta(minutes=5),
            JWT_IMPLICIT_REFRESH_DELTATIME=timedelta(minutes=10),
            **config,
        )
    )
    app = FastAPI()
    auth.handle_errors(app)
    app.middleware("http")(auth.implicit_refresh_middleware)

    @app.get("/protected", dependencies=[Depends(auth.access_token_required)])
    def protected():
        return "ok"

    return auth, app


def client_with(auth: AuthX, app: FastAPI, token: str) -> TestClient:
    return TestClient(app, cookies={auth.config.JWT_ACCESS_COOKIE_NAME: token})


def test_implicit_refresh_ignores_a_revoked_token():
    auth, app = make_refreshing_app()
    revoked = set()
    auth.set_token_blocklist(lambda token: token in revoked)
    token = auth.create_access_token("someone")

    assert client_with(auth, app, token).get("/protected").headers.get("set-cookie")

    revoked.add(token)
    response = client_with(auth, app, token).get("/protected")
    assert response.status_code == 401
    assert "set-cookie" not in response.headers


def test_implicit_refresh_keeps_custom_claims_and_scopes():
    auth, app = make_refreshing_app()
    token = auth.create_access_token("someone", data={"account_status": "suspended"}, scopes=["read"])

    response = client_with(auth, app, token).get("/protected")

    payload = auth._decode_token(response.cookies[auth.config.JWT_ACCESS_COOKIE_NAME])
    assert payload.extra_dict == {"account_status": "suspended"}
    assert payload.scopes == ["read"]


def test_implicit_refresh_does_not_undo_a_logout_or_login():
    auth, app = make_refreshing_app()
    name = auth.config.JWT_ACCESS_COOKIE_NAME

    @app.post("/logout")
    def logout(response: Response):
        auth.unset_access_cookies(response)

    @app.post("/login")
    def login(response: Response):
        auth.set_access_cookies(auth.create_access_token("new-user"), response)

    old = auth.create_access_token("old-user")

    client = client_with(auth, app, old)
    cookies = [c for c in client.post("/logout").headers.get_list("set-cookie") if c.startswith(name)]
    assert len(cookies) == 1
    assert cookies[0].startswith(f'{name}=""')

    cookies = [
        c for c in client_with(auth, app, old).post("/login").headers.get_list("set-cookie") if c.startswith(name)
    ]
    assert len(cookies) == 1
    assert auth._decode_token(cookies[0].split(";")[0].split("=", 1)[1]).sub == "new-user"


async def test_implicit_refresh_ignores_a_revoked_session():
    auth, app = make_refreshing_app(JWT_SESSION_TRACKING=True)
    auth.set_session_store(InMemorySessionStore())
    session = await auth.create_session(uid="someone")
    token = auth.create_access_token("someone", data={"session_id": session.session_id})

    assert client_with(auth, app, token).get("/protected").headers.get("set-cookie")

    await auth.revoke_session(session.session_id)
    assert "set-cookie" not in client_with(auth, app, token).get("/protected").headers


@pytest.mark.parametrize("backend", ["blocklist", "session store"])
def test_implicit_refresh_keeps_the_response_if_a_backend_fails(backend, caplog):
    auth, app = make_refreshing_app(JWT_SESSION_TRACKING=backend == "session store")
    if backend == "blocklist":
        auth.set_token_blocklist(Mock(side_effect=ConnectionError("backend is down")))
    else:
        auth.set_session_store(Mock(get=Mock(side_effect=ConnectionError("backend is down"))))

    @app.get("/public")
    def public():
        return "ok"

    token = auth.create_access_token("someone", data={"session_id": "some-session"})
    response = client_with(auth, app, token).get("/public")

    assert response.status_code == 200
    assert "set-cookie" not in response.headers
    assert "Implicit refresh failed" in caplog.text
