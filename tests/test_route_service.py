import pytest  # noqa
from services.route_service import haversine, estimate_time


def test_haversine_zero_points():
    """Test distance calculation with no points."""

    assert haversine([]) == 0


def test_estimate_time_invalid_speed():
    """Test time estimation with invalid speed."""

    assert estimate_time(100, 0) is None


def test_haversine_two_points():
    """Test distance calculation between two points."""

    pts: list[list[float]] = [
        [0.0, 0.0],
        [0.0, 1.0],
    ]
    dist = haversine(pts)
    assert dist > 60 and dist < 70  # ~69 miles


def test_estimate_time_valid():
    """Test time estimation with a valid speed."""

    assert estimate_time(100, 50) == 2


def test_estimate_time_none():
    """Test time estimation returns None for zero speed."""

    assert estimate_time(100, 0) is None
