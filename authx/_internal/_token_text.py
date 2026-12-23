"""Helpers for signatures that can be written in more than one way.

The signature is the only part of a token that nobody signs. Whoever holds a
token can therefore rewrite it, and a blocklist of token texts would not know
the new text.
"""

import base64
from typing import Optional

import jwt

# The length of "s" in bytes, and the order of the curve.
_ECDSA_CURVES: dict[str, tuple[int, int]] = {
    "ES256": (32, 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551),
    "ES256K": (32, 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141),
    "ES384": (
        48,
        0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973,
    ),
    "ES512": (
        66,
        0x01FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFA51868783BF2F966B7FCC0148F709A5D03BB5C9B8899C47AEBB6FB71E91386409,
    ),
}


def _decode(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def _encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def has_standard_signature(token: str) -> bool:
    """Tell whether the signature is written the way RFC 7515 asks for.

    Decoders also accept padding, characters outside the alphabet and unused
    bits in the last character. Each of them gives the same token another text.
    """
    signature = token.rpartition(".")[2]
    try:
        return _encode(_decode(signature)) == signature
    except ValueError:
        return False


def get_twin_token(token: str) -> Optional[str]:
    """Return the same token with the other valid ECDSA signature.

    For each ECDSA signature (r, s), the signature (r, -s) is valid too, and no
    key is needed to calculate it. Tokens with other algorithms have no twin.
    """
    signed, _, signature = token.rpartition(".")
    try:
        algorithm = jwt.get_unverified_header(token).get("alg")
        raw = _decode(signature)
    except (jwt.InvalidTokenError, ValueError, RecursionError):
        return None  # not a token, so verifying it fails
    if algorithm not in _ECDSA_CURVES:
        return None
    size, order = _ECDSA_CURVES[algorithm]
    s = int.from_bytes(raw[size:], "big")
    if len(raw) != 2 * size or not 0 < s < order:
        return None
    return f"{signed}.{_encode(raw[:size] + (order - s).to_bytes(size, 'big'))}"
