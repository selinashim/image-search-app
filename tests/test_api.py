import numpy as np
from fastapi.testclient import TestClient

import main
from ranker import _normalize

client = TestClient(main.app)

FAKE = [
    {"id": "a", "title": "Dog", "thumbnail": "t1", "url": "u1",
     "creator": "Kim", "license": "by", "source_page": "p1"},
    {"id": "b", "title": "Cat", "thumbnail": "t2", "url": "u2",
     "creator": "Lee", "license": "cc0", "source_page": "p2"},
]


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["message"] == "Hello, Image Search!"


def test_basic_search_returns_items(monkeypatch):
    monkeypatch.setattr(main, "fetch_page", lambda q, page, headers: FAKE)
    r = client.get("/search", params={"q": "dog"})
    assert r.status_code == 200
    assert [x["id"] for x in r.json()] == ["a", "b"]


def test_ai_mode_uses_reranker(monkeypatch):
    monkeypatch.setattr(main, "fetch_page", lambda q, page, headers: FAKE)
    monkeypatch.setattr(main, "rerank", lambda q, items: list(reversed(items)))
    r = client.get("/search", params={"q": "dog", "mode": "ai"})
    assert r.status_code == 200
    assert len(r.json()) == 4


def test_missing_query_is_rejected():
    assert client.get("/search").status_code == 422


def test_normalize_gives_length_one():
    v = _normalize(np.array([3.0, 4.0]))
    assert abs(np.linalg.norm(v) - 1.0) < 1e-9