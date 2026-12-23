"""A blocked token must stay blocked, however its signature is written."""

import base64
import string

import jwt
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec, rsa
from fastapi import Depends, FastAPI, WebSocket
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from authx import AuthX, AuthXConfig
from authx._internal._token_text import get_twin_token, has_standard_signature
from authx.exceptions import JWTDecodeError
from authx.token import create_token, decode_token

SECRET = "a-secret-that-is-long-enough-for-every-algorithm-of-the-hs-family-0123"
CURVES = {"ES256": ec.SECP256R1(), "ES256K": ec.SECP256K1(), "ES384": ec.SECP384R1(), "ES512": ec.SECP521R1()}


def key_pair(algorithm: str) -> tuple[str, str]:
    """Return a private and a public key in PEM format."""
    if algorithm in CURVES:
        key = ec.generate_private_key(CURVES[algorithm])
    else:
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    private = key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()
    )
    public = key.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
    return private.decode(), public.decode()


def make_auth(algorithm: str) -> AuthX:
    settings: dict = {"JWT_SECRET_KEY": SECRET}
    if not algorithm.startswith("HS"):
        private, public = key_pair(algorithm)
        settings = {"JWT_PRIVATE_KEY": private, "JWT_PUBLIC_KEY": public}
    return AuthX(
        config=AuthXConfig(
            JWT_ALGORITHM=algorithm,
            JWT_DECODE_ALGORITHMS=[algorithm],
            JWT_TOKEN_LOCATION=["headers", "cookies", "json", "query"],
            JWT_COOKIE_CSRF_PROTECT=False,
            **settings,
        )
    )


def make_client(auth: AuthX, blocked: set[str]) -> TestClient:
    app = FastAPI()
    auth.handle_errors(app)
    auth.set_token_blocklist(lambda token: token in blocked)

    @app.post("/access", dependencies=[Depends(auth.access_token_required)])
    def access():
        return {}

    @app.post("/refresh", dependencies=[Depends(auth.refresh_token_required)])
    def refresh():
        return {}

    @app.websocket("/ws")
    async def ws(websocket: WebSocket, _=auth.WS_AUTH_REQUIRED):
        await websocket.accept()
        await websocket.close()

    return TestClient(app)


def rewritten(token: str) -> list[str]:
    """Return other texts whose signature decodes to the same bytes in a lenient decoder."""
    signed, _, signature = token.rpartition(".")
    raw = base64.urlsafe_b64decode(signature + "=" * (-len(signature) % 4))
    forms = [token + "=" * count for count in range(1, 5)]
    forms += [f"{signed}.{signature[:9]}{extra}{signature[9:]}" for extra in ("!", "!!!!", " ", "\n", "\u200b", "é")]
    forms += [token + "\n", token + " "]
    for last in string.ascii_letters + string.digits + "-_":
        text = signature[:-1] + last
        if text != signature and base64.urlsafe_b64decode(text + "=" * (-len(text) % 4)) == raw:
            forms.append(f"{signed}.{text}")
    return forms


@pytest.mark.parametrize("algorithm", ["HS256", "HS384", "HS512", "RS256", "PS512", *CURVES])
@pytest.mark.parametrize("path", ["/access", "/refresh"])
def test_blocked_token_stays_blocked_in_every_form(algorithm, path):
    auth = make_auth(algorithm)
    blocked: set[str] = set()
    client = make_client(auth, blocked)
    token = auth.create_access_token("user") if path == "/access" else auth.create_refresh_token("user")

    def status(text: str) -> int:
        name = auth.config.JWT_JSON_KEY if path == "/access" else auth.config.JWT_REFRESH_JSON_KEY
        return client.post(path, json={name: text}).status_code

    assert status(token) == 200
    twin = get_twin_token(token, algorithm)
    assert (twin is not None) == (algorithm in CURVES)

    blocked.add(token)
    accepted = [form for form in [token, *rewritten(token), *([twin] if twin else [])] if status(form) == 200]
    assert accepted == []


@pytest.mark.parametrize("algorithm", CURVES)
def test_logout_with_the_twin_blocks_the_issued_token(algorithm):
    auth = make_auth(algorithm)
    blocked: set[str] = set()
    client = make_client(auth, blocked)
    token = auth.create_access_token("user")
    twin = get_twin_token(token, algorithm)
    assert twin is not None and twin != token and get_twin_token(twin, algorithm) == token

    headers = {"Authorization": f"Bearer {twin}"}
    assert client.post("/access", headers=headers).status_code == 200  # a valid signature, as the standard says
    blocked.add(twin)
    assert client.post("/access", headers=headers).status_code == 401
    assert client.post("/access", headers={"Authorization": f"Bearer {token}"}).status_code == 401


@pytest.mark.parametrize("algorithm", ["HS256", "ES256"])
def test_blocked_token_stays_blocked_on_a_websocket(algorithm):
    auth = make_auth(algorithm)
    blocked: set[str] = set()
    client = make_client(auth, blocked)
    token = auth.create_access_token("user")
    with client.websocket_connect("/ws", params={"token": token}):
        pass

    blocked.add(token)
    for form in [token, token + "=", token + "==", get_twin_token(token, algorithm) or token]:
        with pytest.raises(WebSocketDisconnect), client.websocket_connect("/ws", params={"token": form}):
            pass  # pragma: no cover


@pytest.mark.parametrize("header", ['{"alg":["ES256"]}', '{"alg":{}}', '{"alg":null}', "{}", "[]", "text"])
def test_token_with_a_strange_header_is_refused(header):
    client = make_client(make_auth("ES256"), set())
    first = base64.urlsafe_b64encode(header.encode()).rstrip(b"=").decode()
    response = client.post("/access", headers={"Authorization": f"Bearer {first}.e30.{'B' * 86}"})
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_blocklist_is_asked_about_both_ecdsa_signatures():
    asked: list[str] = []

    async def callback(token: str) -> bool:
        asked.append(token)
        return False

    auth = make_auth("ES256")
    auth.set_token_blocklist(callback)
    token = auth.create_access_token("user")
    assert await auth.is_token_in_blocklist(token) is False
    assert asked == [token, get_twin_token(token, "ES256")]

    asked.clear()
    auth = make_auth("HS256")
    auth.set_token_blocklist(callback)
    token = auth.create_access_token("user")
    assert await auth.is_token_in_blocklist(token) is False
    assert asked == [token]


def test_decode_token_refuses_another_text():
    token = create_token(uid="user", key=SECRET)
    assert has_standard_signature(token)
    assert decode_token(token, key=SECRET)["sub"] == "user"
    for form in rewritten(token):
        assert not has_standard_signature(form)
        with pytest.raises(JWTDecodeError):
            decode_token(form, key=SECRET)


def test_decode_token_checks_the_text_itself(monkeypatch):
    """Which other texts PyJWT accepts depends on its version."""
    monkeypatch.setattr(jwt, "decode", lambda **_: {"sub": "user"})
    token = create_token(uid="user", key=SECRET)
    assert decode_token(token, key=SECRET) == {"sub": "user"}
    with pytest.raises(JWTDecodeError, match="RFC 7515"):
        decode_token(token + "=", key=SECRET)
    assert decode_token(token + "=", key=SECRET, verify=False) == {"sub": "user"}


ES256_HEADER = base64.urlsafe_b64encode(b'{"alg":"ES256"}').rstrip(b"=").decode()


@pytest.mark.parametrize(
    "token",
    [
        "",
        "text",
        "a.b.c",
        "é.é.é",
        jwt.encode({"sub": "user"}, SECRET, "HS256"),
        f"{ES256_HEADER}.e30.",
        f"{ES256_HEADER}.e30.A",  # not base64
        f"{ES256_HEADER}.e30.{'B' * 84}",  # too short
        f"{ES256_HEADER}.e30.{'A' * 86}",  # s is 0
        f"{ES256_HEADER}.e30.{'_' * 85}w",  # s is larger than the order of the curve
    ],
)
def test_no_twin_without_a_valid_ecdsa_signature(token):
    assert get_twin_token(token, "ES256") is None
