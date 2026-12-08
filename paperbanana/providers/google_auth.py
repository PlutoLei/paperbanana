"""Shared Google Gen AI authentication selection."""

from __future__ import annotations

import os
from typing import Optional


_TRUE_VALUES = {"1", "true"}


def vertex_ai_enabled() -> bool:
    return os.environ.get("GOOGLE_GENAI_USE_VERTEXAI", "").lower() in _TRUE_VALUES


def vertex_ai_ready() -> bool:
    return vertex_ai_enabled() and bool(os.environ.get("GOOGLE_CLOUD_PROJECT"))


def google_auth_available(api_key: Optional[str]) -> bool:
    return vertex_ai_ready() or bool(api_key and api_key.strip())


# Per-request timeout. The SDK default is none, so a connection that stalls
# (e.g. a proxy node dying mid-request) hangs indefinitely; with a timeout the
# provider's retry opens a fresh connection. 300s clears the slowest healthy
# call seen locally (4K gemini-3-pro-image: p95 109s, max 236s over 72 runs).
REQUEST_TIMEOUT_S = 300


def create_genai_client(api_key: Optional[str], base_url: Optional[str] = None):
    from google import genai

    http_options = {"timeout": REQUEST_TIMEOUT_S * 1000}  # SDK expects milliseconds
    if base_url:
        http_options["base_url"] = base_url
    if vertex_ai_ready():
        return genai.Client(http_options=http_options)
    return genai.Client(api_key=api_key, http_options=http_options)
