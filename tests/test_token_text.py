"""A blocked token must stay blocked, however its signature is written."""

import base64
import string

import pytest

from authx._internal._token_text import has_standard_signature
from authx.exceptions import JWTDecodeError
from authx.token import create_token, decode_token

SECRET = "a-secret-that-is-long-enough-for-every-algorithm-of-the-hs-family-0123"


def rewritten(token: str) -> list[str]:
    """Return other texts whose signature decodes to the same bytes in a lenient decoder."""
    signed, _, signature = token.rpartition(".")
    raw = base64.urlsafe_b64decode(signature + "=" * (-len(signature) % 4))
    forms = [token + "=" * count for count in range(1, 5)]
    forms += [f"{signed}.{signature[:9]}{extra}{signature[9:]}" for extra in ("!", "!!!!", " ", "\n", "\u200b", "é")]
    forms += [token + "\n", token + " ", f"{signed}.{signature.replace('-', '+').replace('_', '/')}+"]
    for last in string.ascii_letters + string.digits + "-_":
        text = signature[:-1] + last
        if text != signature and base64.urlsafe_b64decode(text + "=" * (-len(text) % 4)) == raw:
            forms.append(f"{signed}.{text}")
    return forms


def test_decode_token_refuses_another_text():
    token = create_token(uid="user", key=SECRET)
    assert has_standard_signature(token)
    assert decode_token(token, key=SECRET)["sub"] == "user"
    for form in rewritten(token):
        assert not has_standard_signature(form)
        with pytest.raises(JWTDecodeError):
            decode_token(form, key=SECRET)


def test_decode_token_without_verification_reads_any_text():
    token = create_token(uid="user", key=SECRET)
    assert decode_token(token + "=", key=SECRET, verify=False)["sub"] == "user"
