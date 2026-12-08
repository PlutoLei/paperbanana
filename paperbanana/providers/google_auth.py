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


def create_genai_client(api_key: Optional[str], base_url: Optional[str] = None):
    from google import genai

    kwargs = {"http_options": {"base_url": base_url}} if base_url else {}
    if vertex_ai_ready():
        return genai.Client(**kwargs)
    return genai.Client(api_key=api_key, **kwargs)
