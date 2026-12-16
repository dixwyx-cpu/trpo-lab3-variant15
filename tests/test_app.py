import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient

from app import app, count_occurrences


client = TestClient(app)


def test_kmp_counts_overlapping_matches():
    assert count_occurrences("aaaa", "aa") == 3


def test_kmp_counts_cyrillic_matches():
    assert count_occurrences("онлайн-курсы и онлайн-обучение", "онлайн") == 2


def test_endpoint_returns_count():
    response = client.post(
        "/api/v1/count-occurrences",
        json={"text": "abababa", "pattern": "aba"},
    )
    assert response.status_code == 200
    assert response.json() == {"count": 3}


def test_endpoint_returns_zero_when_no_match():
    response = client.post(
        "/api/v1/count-occurrences",
        json={"text": "сервер", "pattern": "клиент"},
    )
    assert response.status_code == 200
    assert response.json() == {"count": 0}


def test_empty_source_is_valid():
    response = client.post(
        "/api/v1/count-occurrences",
        json={"text": "", "pattern": "abc"},
    )
    assert response.status_code == 200
    assert response.json() == {"count": 0}


def test_empty_pattern_is_rejected():
    response = client.post(
        "/api/v1/count-occurrences",
        json={"text": "abc", "pattern": ""},
    )
    assert response.status_code == 422


def test_missing_field_is_rejected():
    response = client.post(
        "/api/v1/count-occurrences",
        json={"text": "abc"},
    )
    assert response.status_code == 422


def test_non_string_field_is_rejected():
    response = client.post(
        "/api/v1/count-occurrences",
        json={"text": 123, "pattern": "1"},
    )
    assert response.status_code == 422
