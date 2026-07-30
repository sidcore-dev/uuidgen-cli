"""Core UUID generation logic for uuidgen-cli."""
from __future__ import annotations

import uuid

SUPPORTED_VERSIONS = (1, 4)


def generate_uuid(version: int = 4) -> uuid.UUID:
    """Generate a single UUID of the given version.

    Only version 1 (time+MAC based) and version 4 (random) are supported,
    since those are the two the stdlib `uuid` module can produce without
    extra input (namespace/name) from the caller.
    """
    if version == 1:
        return uuid.uuid1()
    if version == 4:
        return uuid.uuid4()
    raise ValueError(f"unsupported UUID version: {version!r} (supported: {SUPPORTED_VERSIONS})")


def generate_uuids(count: int = 1, version: int = 4) -> list[uuid.UUID]:
    """Generate `count` UUIDs of the given version."""
    if count < 1:
        raise ValueError("count must be at least 1")
    return [generate_uuid(version) for _ in range(count)]


def format_uuid(value: uuid.UUID, upper: bool = False, no_dashes: bool = False) -> str:
    """Render a UUID as text, honoring the requested formatting."""
    text = str(value)
    if no_dashes:
        text = text.replace("-", "")
    if upper:
        text = text.upper()
    return text
