"""Helpers for signatures that can be written in more than one way.

The signature is the only part of a token that nobody signs. Whoever holds a
token can therefore rewrite it, and a blocklist of token texts would not know
the new text.
"""

import base64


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
