"""fs.build must never treat a failed index download as an empty index (that overwrote index.json on Dec 10, 2026)."""
import subprocess

import pytest

from fs import build


def _cp(code: int, out: str = "", err: str = "") -> subprocess.CompletedProcess:
    return subprocess.CompletedProcess([], code, out, err)


def test_outage_stops_the_build_instead_of_returning_empty(monkeypatch):
    calls = []
    monkeypatch.setattr(build, "gh", lambda *a, **k: calls.append(a) or _cp(1, err="HTTP 503: Service Unavailable"))
    with pytest.raises(SystemExit):
        build.published_index(tries=3, wait=0)
    assert len(calls) == 3 and all(c[0] == "release" and c[1] == "download" for c in calls)


def test_retry_then_success(monkeypatch):
    seq = iter([_cp(1, err="HTTP 504"), _cp(0, out='[{"id": "scam-01"}]')])
    monkeypatch.setattr(build, "gh", lambda *a, **k: next(seq))
    assert list(build.published_index(tries=3, wait=0)) == ["scam-01"]


def test_missing_release_means_nothing_published(monkeypatch):
    calls = []
    def fake(*a, **k):
        calls.append(a)
        return _cp(1, err="release not found") if a[1] == "download" else _cp(0)
    monkeypatch.setattr(build, "gh", fake)
    assert build.published_index(tries=3, wait=0) == {}
    assert calls[-1][1] == "create"
