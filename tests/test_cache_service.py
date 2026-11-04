import pytest  # noqa
from unittest.mock import patch

from services.cache_service import (
    normalize_query,
    get_history,
    get_cached_location,
    save_location,
    find_closest_match,
)


def test_normalize_query():
    """Test query trimming and case normalization."""

    assert normalize_query(" London ") == "london"
    assert normalize_query("NeW YoRk") == "new york"


@patch("services.cache_service.cache_manager.get_history")
def test_get_history(mock_hist):
    """Test history retrieval from cache manager."""

    mock_hist.return_value = ["london", "paris"]
    assert get_history() == ["london", "paris"]


@patch("services.cache_service.cache_manager.get_location")
def test_get_cached_location(mock_loc):
    """Test cached location lookup with normalized keys."""

    mock_loc.return_value = (51.5, -0.1)
    assert get_cached_location("London") == (51.5, -0.1)
    mock_loc.assert_called_with("london")  # normalized key


@patch("services.cache_service.cache_manager.save_location")
def test_save_location(mock_save):
    """Test location caching."""

    save_location("London", 10, 20)
    mock_save.assert_called_with("london", 10, 20)


@patch("services.cache_service.cache_manager.get_history")
def test_find_closest_match_empty(mock_hist):
    """Test closest match with empty history."""

    mock_hist.return_value = []
    assert find_closest_match("xyz") is None


@patch("services.cache_service.cache_manager.get_history")
def test_find_closest_match_hit(mock_hist):
    """Test closest match retrieval."""

    mock_hist.return_value = ["london", "paris", "berlin"]
    assert find_closest_match("londn") == "london"
