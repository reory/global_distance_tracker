"""Pytest configuration and shared test fixtures."""

import cache_manager
import pytest


@pytest.fixture(autouse=True)
def isolated_cache(tmp_path, monkeypatch):
    """
    Redirect cache storage to a temporary shelve database for every test.

    This prevents tests from writing mocked coordinates into the real
    application cache. Without this fixture, values used in unit tests
    (for example Berlin=(1, 2) and Paris=(10, 20)) can pollute the
    production cache and cause incorrect map locations at runtime.
    """

    monkeypatch.setattr(
        cache_manager,
        "DB_NAME",
        str(tmp_path / "test_location_cache"),
    )