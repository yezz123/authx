"""Token encoding and decoding functions."""

import datetime
import warnings
from collections.abc import Sequence
from typing import Any, Optional, Union

import jwt
from jwt.exceptions import (
    ExpiredSignatureError,
    InvalidAudienceError,
    InvalidIssuerError,
    InvalidSignatureError,
    InvalidTokenError,
)

from authx._internal._token_text import has_standard_signature
from authx._internal._utils import RESERVED_CLAIMS, get_now, get_now_ts, get_uuid
from authx.exceptions import (
    AuthxArgumentDeprecationWarning,
    JWTDecodeError,
    TokenExpiredError,
    TokenInvalidAudienceError,
    TokenInvalidIssuerError,
    TokenInvalidSignatureError,
)
from authx.types import (
    AlgorithmType,
    DateTimeExpression,
    Numeric,
    StringOrSequence,
    TokenType,
)


def create_token(
    uid: str,
    key: str,
    type: TokenType = "access",
    jti: Optional[str] = None,
    expiry: Optional[DateTimeExpression] = None,
    issued: Optional[Union[Numeric, DateTimeExpression]] = None,
    fresh: bool = False,
    csrf: Optional[str] = None,
    algorithm: AlgorithmType = "HS256",
    headers: Optional[dict[str, Any]] = None,
    audience: Optional[StringOrSequence] = None,
    issuer: Optional[str] = None,
    additional_data: Optional[dict[str, Any]] = None,
    not_before: Optional[Union[Union[float, int], DateTimeExpression]] = None,
    data: Optional[dict[str, Any]] = None,
    ignore_errors: bool = True,
    login_type: Optional[str] = None,
) -> str:
    """Encode a token."""
    now = get_now()

    # Filter additional data to remove JWT claims
    additional_claims = (additional_data or {}) | (data or {})
    if not ignore_errors and RESERVED_CLAIMS.intersection(additional_claims):
        raise ValueError(f"{RESERVED_CLAIMS} are forbidden in additional claims")
    additional_claims = {k: v for k, v in additional_claims.items() if k not in RESERVED_CLAIMS}

    jwt_claims: dict[str, Union[str, bool, float, int, Sequence[str]]] = {
        "sub": uid,
        "jti": jti or get_uuid(),
        "type": type,
    }

    if type == "access":
        jwt_claims["fresh"] = fresh

    if csrf and not isinstance(csrf, str):
        jwt_claims["csrf"] = get_uuid()
    elif isinstance(csrf, str):
        jwt_claims["csrf"] = csrf

    if isinstance(issued, datetime.datetime):
        jwt_claims["iat"] = issued.timestamp()
    elif isinstance(issued, (float, int)):
        jwt_claims["iat"] = issued
    else:
        jwt_claims["iat"] = get_now_ts()

    if isinstance(expiry, datetime.datetime):
        jwt_claims["exp"] = expiry.timestamp()
    elif isinstance(expiry, datetime.timedelta):
        jwt_claims["exp"] = (now + expiry).timestamp()
    elif isinstance(expiry, (float, int)):
        jwt_claims["exp"] = expiry

    if audience:
        jwt_claims["aud"] = audience
    if issuer:
        jwt_claims["iss"] = issuer
    if login_type is not None:
        jwt_claims["login_type"] = login_type

    if isinstance(not_before, datetime.datetime):
        jwt_claims["nbf"] = not_before.timestamp()
    elif isinstance(not_before, datetime.timedelta):
        jwt_claims["nbf"] = (now + not_before).timestamp()
    elif isinstance(not_before, (int, float)):
        jwt_claims["nbf"] = not_before

    payload = additional_claims | jwt_claims

    return jwt.encode(payload=payload, key=key, algorithm=algorithm, headers=headers)


def decode_token(
    token: str,
    key: str,
    algorithms: Optional[Sequence[AlgorithmType]] = None,
    audience: Optional[StringOrSequence] = None,
    issuer: Optional[str] = None,
    verify: bool = True,
    data: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    """Decode a token."""
    if not token:
        raise JWTDecodeError("Token must not be empty")

    if data is not None:
        warnings.warn(
            "passing data keyword argument to decode_token() is deprecated and will be removed in authx version 2.",
            AuthxArgumentDeprecationWarning,
            stacklevel=2,
        )

    # Default to HS256 if no algorithms are provided
    if algorithms is None:  # pragma: no cover
        algorithms = ["HS256"]  # pragma: no cover
    # Explicitly cast algorithms to list[str]
    # to avoid mypy error: "Value of type "Optional[Sequence[AlgorithmType]]" is not indexable"
    algorithm: list[str] = list(algorithms) if algorithms else ["HS256"]
    try:
        payload: dict[str, Any] = jwt.decode(
            jwt=token,
            key=key,
            algorithms=algorithm,
            audience=audience,
            issuer=issuer,
            options={"verify_signature": verify},
        )
    except ExpiredSignatureError as e:
        raise TokenExpiredError("Token has expired") from e
    except InvalidSignatureError as e:
        raise TokenInvalidSignatureError("Signature verification failed") from e
    except InvalidAudienceError as e:
        raise TokenInvalidAudienceError("Invalid audience") from e
    except InvalidIssuerError as e:
        raise TokenInvalidIssuerError("Invalid issuer") from e
    except InvalidTokenError as e:
        raise JWTDecodeError(f"Invalid token: {e}") from e

    # PyJWT reads more than one text for the same signature. With only one allowed, a blocked token has no other name.
    if verify and not has_standard_signature(token):
        raise JWTDecodeError("Invalid token: the signature is not written as RFC 7515 asks for")
    return payload
