"""google_auth: the shared Gen AI client gives up on a stalled connection."""

from __future__ import annotations

import socket
import threading
import time

import pytest

pytest.importorskip("google.genai")

from paperbanana.providers import google_auth  # noqa: E402


def test_stalled_connection_times_out(monkeypatch):
    """A server that accepts but never answers must not hang the caller."""
    monkeypatch.delenv("GOOGLE_GENAI_USE_VERTEXAI", raising=False)
    monkeypatch.setattr(google_auth, "REQUEST_TIMEOUT_S", 1)

    server = socket.socket()
    server.bind(("127.0.0.1", 0))
    server.listen()
    accepted = []
    threading.Thread(target=lambda: accepted.append(server.accept()), daemon=True).start()
    try:
        client = google_auth.create_genai_client(
            "test-key", f"http://127.0.0.1:{server.getsockname()[1]}"
        )
        start = time.monotonic()
        with pytest.raises(Exception):
            client.models.generate_content(model="gemini-3.1-flash-lite", contents="hi")
        assert time.monotonic() - start < 10
    finally:
        server.close()
