import difflib

import cache_manager


def normalize_query(query: str) -> str:
    """Normalize user input for consistent cache keys."""

    return query.strip().lower()


def get_history():
    """Return sorted list of cached city names."""

    return cache_manager.get_history()


def get_cached_location(query: str):
    """Return (lat, lon) if found in cache, else None."""

    key = normalize_query(query)
    return cache_manager.get_location(key)


def save_location(query: str, lat: float, lon: float):
    """Save coordinates to cache."""

    key = normalize_query(query)
    cache_manager.save_location(key, lat, lon)


def find_closest_match(query: str, cutoff: float = 0.6):
    """
    Return the closest cached city name for typo correction.
    Uses difflib to find the nearest match in history.
    """

    history = get_history()
    matches = difflib.get_close_matches(query, history, n=1, cutoff=cutoff)
    return matches[0] if matches else None
