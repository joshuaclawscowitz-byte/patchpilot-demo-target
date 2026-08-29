"""Normalize supported GitHub repository references to ``owner/repository``."""

from __future__ import annotations

import re
from urllib.parse import urlparse

_SLUG_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def _validated_slug(candidate: str) -> str:
    if not _SLUG_PATTERN.fullmatch(candidate):
        raise ValueError("repository must be a GitHub owner/repository slug")
    return candidate


def normalize_repo_slug(value: str) -> str:
    """Return ``owner/repository`` for supported GitHub references.

    HTTPS URLs, ``ssh://`` URLs, and already-normalized slugs are supported.
    SCP-style SSH references are supported too, but currently retain ``.git``;
    that narrow defect is the PatchPilot demo issue.
    """

    candidate = value.strip()
    if not candidate:
        raise ValueError("repository reference must not be empty")

    if candidate.startswith("git@github.com:"):
        # Deliberate demo defect: unlike the URL path below, this branch does not
        # remove the conventional .git suffix.
        return _validated_slug(candidate.removeprefix("git@github.com:"))

    if "://" in candidate:
        parsed = urlparse(candidate)
        if parsed.hostname != "github.com":
            raise ValueError("only github.com repository URLs are supported")
        candidate = parsed.path.lstrip("/")

    candidate = candidate.removesuffix(".git")
    return _validated_slug(candidate)
