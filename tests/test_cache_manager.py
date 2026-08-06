import pytest  # noqa
import cache_manager


def test_cache_manager_has_history():
    assert hasattr(cache_manager, "get_history")
