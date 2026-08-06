import pytest  # noqa
from services.route_service import haversine, estimate_time


def test_haversine_zero_points():
    assert haversine([]) == 0


def test_estimate_time_invalid_speed():
    assert estimate_time(100, 0) is None


def test_haversine_two_points():
    pts = [[0, 0], [0, 1]]
    dist = haversine(pts)
    assert dist > 60 and dist < 70  # ~69 miles


def test_estimate_time_valid():
    assert estimate_time(100, 50) == 2


def test_estimate_time_none():
    assert estimate_time(100, 0) is None
