"""google_imagen: 429 quota errors wait for the quota window instead of retrying at once."""

from types import SimpleNamespace

from paperbanana.providers.image_gen.google_imagen import _retry_wait


def _state(exc, attempt=1):
    return SimpleNamespace(attempt_number=attempt, outcome=SimpleNamespace(exception=lambda: exc))


def test_rate_limit_waits_at_least_30s():
    assert _retry_wait(_state(SimpleNamespace(code=429))) >= 30.0


def test_other_errors_keep_short_backoff():
    assert _retry_wait(_state(RuntimeError("503"))) < 10.0
