"""A buffering handle for SHA-256, so the core stays off :mod:`hashlib`.

*Created 28 December 2026 (T12: core modules feed chunks to :mod:`integrity`
through this small buffer instead of importing :mod:`hashlib`; D3 keeps the
digest itself in :mod:`integrity`.)*

The core's integrity questions often hash data in pieces.  :func:`sha256`
returns a buffer with the same three methods as a hashlib object -- ``update``,
``digest`` and ``hexdigest`` -- but the bytes are joined and hashed by
:func:`glm_universal.integrity.sha256_hex` and
:func:`glm_universal.integrity.sha256_bytes`.
"""
from __future__ import annotations

from typing import List

from . import integrity

__all__ = ["sha256"]


class _Buffer:
    """The few hashlib methods the core calls, backed by :mod:`integrity`."""

    def __init__(self, data: bytes = b"") -> None:
        self._parts: List[bytes] = [data] if data else []

    def update(self, data: bytes) -> None:
        """Add one chunk of bytes to the hash input."""
        self._parts.append(data)

    def digest(self) -> bytes:
        """Return the raw 32-byte SHA-256 of everything added so far."""
        return integrity.sha256_bytes(b"".join(self._parts))

    def hexdigest(self) -> str:
        """Return the hexadecimal SHA-256 of everything added so far."""
        return integrity.sha256_hex(b"".join(self._parts))


def sha256(data: bytes = b"") -> _Buffer:
    """Return a buffer that hashes ``data`` and later ``update`` calls."""
    return _Buffer(data)
