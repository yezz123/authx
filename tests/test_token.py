import time
from datetime import datetime, timedelta, timezone

import pytest

from authx.exceptions import (
    AuthxArgumentDeprecationWarning,
    JWTDecodeError,
    TokenExpiredError,
    TokenInvalidAudienceError,
    TokenInvalidIssuerError,
    TokenInvalidSignatureError,
)
from authx.token import create_token, decode_token


def test_create_token():
    token = create_token(uid="TEST", key="SECRET", algorithm="HS256", type="TYPE", csrf=False)
    assert isinstance(token, str)


def test_encode_decode_token():
    KEY = "SECRET"
    ALGO = "HS256"

    token = create_token(uid="TEST", key=KEY, algorithm=ALGO, type="TYPE", csrf=False)

    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)

    assert "sub" in payload
    assert "jti" in payload
    assert "type" in payload
    assert "iat" in payload
    assert payload.get("sub") == "TEST"
    assert payload.get("type") == "TYPE"
    assert payload.get("iat") is not None
    assert payload.get("jti") is not None
    assert isinstance(payload.get("iat"), float)
    assert isinstance(payload.get("jti"), str)


def test_create_token_with_iat_claims():
    KEY = "SECRET"
    ALGO = "HS256"

    now = datetime.now(tz=timezone.utc)

    # Issued as datetime.datetime
    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        issued=now,
    )
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)

    assert payload.get("iat") is not None
    assert isinstance(payload.get("iat"), float)
    assert datetime.fromtimestamp(payload.get("iat"), tz=timezone.utc) == now

    # Issued as datetime.datetime
    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        issued=1678225769.943363,
    )
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)

    assert payload.get("iat") is not None
    assert isinstance(payload.get("iat"), float)
    assert int(payload.get("iat")) == int(1678225769.943363)


@pytest.mark.parametrize("claim,argument", [("exp", "expiry"), ("nbf", "not_before")])
def test_create_token_with_timed_claims(claim, argument):
    KEY = "SECRET"
    ALGO = "HS256"

    # Expiry as datetime.datetime
    now = datetime.now(tz=timezone.utc)
    token = create_token(uid="TEST", key=KEY, algorithm=ALGO, type="TYPE", csrf=False, **{argument: now})
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)

    assert payload.get(claim) is not None
    assert isinstance(payload.get(claim), float)
    assert datetime.fromtimestamp(payload.get(claim), tz=timezone.utc) == now

    # Expiry as numeric
    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        **{argument: 1678225769.943363},
    )
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)

    assert payload.get(claim) is not None
    assert isinstance(payload.get(claim), float)
    assert int(payload.get(claim)) == int(1678225769.943363)

    # Expiry as numeric
    now = datetime.now(tz=timezone.utc)
    dt = timedelta(minutes=10)
    token = create_token(uid="TEST", key=KEY, algorithm=ALGO, type="TYPE", csrf=False, **{argument: dt})
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)

    assert payload.get(claim) is not None
    assert isinstance(payload.get(claim), float)
    assert abs((now + dt).timestamp() - payload.get(claim)) < 1


def test_create_token_with_fresh_claims():
    KEY = "SECRET"
    ALGO = "HS256"

    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        fresh=True,
        csrf=False,
    )
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)

    assert payload.get("fresh") is None

    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="access",
        fresh=True,
        csrf=False,
    )
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)
    assert payload.get("fresh") is not None
    assert payload.get("fresh") is True


def test_create_token_with_additional_claims():
    KEY = "SECRET"
    ALGO = "HS256"

    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        additional_data={"sub": "OVERRIDE", "foo": "bar"},
        ignore_errors=True,
    )
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)
    assert payload.get("sub") == "TEST"
    assert payload.get("foo") == "bar"


def test_create_token_with_issuer():
    KEY = "SECRET"
    ALGO = "HS256"

    iat = datetime(2000, 1, 1, 12, 0)

    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        issued=iat,
        issuer="TESTING",
    )

    with pytest.raises(JWTDecodeError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True, issuer="BAD_ISSUER")

    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=True)
    assert payload.get("iss") == "TESTING"
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=True, issuer="TESTING")
    assert payload.get("iss") == "TESTING"


def test_create_token_with_audience():
    KEY = "SECRET"
    ALGO = "HS256"

    iat = datetime(2000, 1, 1, 12, 0)

    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        issued=iat,
        audience=["TESTING", "AUTHX"],
    )

    with pytest.raises(JWTDecodeError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True, audience="BAD_AUDIENCE")
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True)

    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=True, audience=["TESTING"])
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=True, audience="TESTING")
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=True, audience=["AUTHX"])
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=True, audience="AUTHX")
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=True, audience=["TESTING", "AUTHX"])
    assert payload.get("aud") == ["TESTING", "AUTHX"]


def test_create_token_with_csrf_claim():
    KEY = "SECRET"
    ALGO = "HS256"

    token = create_token(uid="TEST", key=KEY, algorithm=ALGO, type="TYPE", csrf=False)
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)
    assert payload.get("csrf") is None

    token = create_token(uid="TEST", key=KEY, algorithm=ALGO, type="TYPE", csrf=True)
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)
    assert payload.get("csrf") is not None
    assert isinstance(payload.get("csrf"), str)

    token = create_token(uid="TEST", key=KEY, algorithm=ALGO, type="TYPE", csrf="Test")
    payload = decode_token(token, key=KEY, algorithms=[ALGO], verify=False)
    assert payload.get("csrf") is not None
    assert isinstance(payload.get("csrf"), str)
    assert payload.get("csrf") == "Test"


@pytest.mark.parametrize(
    "claim", ["fresh", "csrf", "iat", "exp", "iss", "aud", "type", "jti", "nbf", "sub", "login_type"]
)
def test_create_token_with_additional_claims_exception(claim):
    KEY = "SECRET"
    ALGO = "HS256"

    with pytest.raises(ValueError):
        create_token(
            uid="TEST",
            key=KEY,
            algorithm=ALGO,
            type="TYPE",
            csrf=False,
            additional_data={claim: "OVERRIDE"},
            ignore_errors=False,
        )


@pytest.mark.parametrize("parameter", ["additional_data", "data"])
def test_create_token_ignores_reserved_claims(parameter):
    token = create_token(
        uid="user", key="SECRET", **{parameter: {"sub": "admin", "fresh": True, "type": "refresh", "role": "x"}}
    )
    payload = decode_token(token, key="SECRET", algorithms=["HS256"])

    assert (payload["sub"], payload["fresh"], payload["type"], payload["role"]) == ("user", False, "access", "x")

    with pytest.raises(ValueError):
        create_token(uid="user", key="SECRET", ignore_errors=False, **{parameter: {"sub": "admin"}})


def test_verify_token():
    KEY = "SECRET"
    ALGO = "HS256"
    SLEEP_TIME = 2

    # Test iat Error
    iat = datetime.now(tz=timezone.utc) + timedelta(seconds=SLEEP_TIME)
    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        issued=iat,
    )

    # Test iat Valid
    iat = datetime(2000, 1, 1, 12, 0)
    token = create_token(uid="TEST", key=KEY, algorithm=ALGO, type="TYPE", csrf=False, issued=iat)
    decode_token(token, key=KEY, algorithms=[ALGO], verify=True)

    # Test exp Valid
    exp = timedelta(seconds=SLEEP_TIME)
    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        issued=iat,
        expiry=exp,
    )
    decode_token(token, key=KEY, algorithms=[ALGO], verify=True)
    time.sleep(SLEEP_TIME)
    with pytest.raises(JWTDecodeError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True)

    # Test nbf Valid
    nbf = timedelta(seconds=SLEEP_TIME)
    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="TYPE",
        csrf=False,
        issued=iat,
        not_before=nbf,
    )
    with pytest.raises(JWTDecodeError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True)
    time.sleep(SLEEP_TIME)
    decode_token(token, key=KEY, algorithms=[ALGO], verify=True)


def test_decode_token_raise_data_argument_deprecated():
    KEY = "SECRET"

    token = create_token(uid="TEST", key="SECRET")
    expected_warning_message = (
        r".*passing data keyword argument to decode_token\(\) is deprecated and will be removed in authx version 2.*"
    )

    with pytest.warns(AuthxArgumentDeprecationWarning, match=expected_warning_message):
        decode_token(token, key=KEY, data={})


def test_decode_token_empty_raises_jwt_decode_error():
    with pytest.raises(JWTDecodeError, match="Token must not be empty"):
        decode_token("", key="SECRET")


def test_decode_token_expired_raises_token_expired_error():
    KEY = "SECRET"
    ALGO = "HS256"

    # Create a token that expires immediately (in the past)
    past = datetime.now(tz=timezone.utc) - timedelta(seconds=10)
    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="access",
        csrf=False,
        expiry=past,
    )

    with pytest.raises(TokenExpiredError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True)

    # TokenExpiredError is a subclass of JWTDecodeError for backward compatibility
    with pytest.raises(JWTDecodeError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True)


def test_decode_token_invalid_signature_raises_token_invalid_signature_error():
    KEY = "SECRET"
    WRONG_KEY = "WRONG_SECRET"
    ALGO = "HS256"

    token = create_token(uid="TEST", key=KEY, algorithm=ALGO, type="access", csrf=False)

    with pytest.raises(TokenInvalidSignatureError):
        decode_token(token, key=WRONG_KEY, algorithms=[ALGO], verify=True)

    # TokenInvalidSignatureError is a subclass of JWTDecodeError for backward compatibility
    with pytest.raises(JWTDecodeError):
        decode_token(token, key=WRONG_KEY, algorithms=[ALGO], verify=True)


def test_decode_token_invalid_issuer_raises_token_invalid_issuer_error():
    KEY = "SECRET"
    ALGO = "HS256"

    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="access",
        csrf=False,
        issuer="VALID_ISSUER",
    )

    with pytest.raises(TokenInvalidIssuerError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True, issuer="BAD_ISSUER")

    # TokenInvalidIssuerError is a subclass of JWTDecodeError for backward compatibility
    with pytest.raises(JWTDecodeError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True, issuer="BAD_ISSUER")


def test_decode_token_invalid_audience_raises_token_invalid_audience_error():
    KEY = "SECRET"
    ALGO = "HS256"

    token = create_token(
        uid="TEST",
        key=KEY,
        algorithm=ALGO,
        type="access",
        csrf=False,
        audience=["VALID_AUDIENCE"],
    )

    with pytest.raises(TokenInvalidAudienceError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True, audience="BAD_AUDIENCE")

    # TokenInvalidAudienceError is a subclass of JWTDecodeError for backward compatibility
    with pytest.raises(JWTDecodeError):
        decode_token(token, key=KEY, algorithms=[ALGO], verify=True, audience="BAD_AUDIENCE")
