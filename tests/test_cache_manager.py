import pytest  # noqa
import cache_manager


def test_cache_manager_has_history():
    """Test cache manager history support."""

    assert hasattr(cache_manager, "get_history")
