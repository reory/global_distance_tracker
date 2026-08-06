from geopy.geocoders import Nominatim

from logger_config import get_logger
from services.cache_service import (
    find_closest_match,
    get_cached_location,
    save_location,
)

log = get_logger("GeoDistanceTracker")


def geocode_query(query: str):
    """
    Geocode a city name with cache lookup and fuzzy matching.
    Returns (lat, lon, corrected_query) or (None, None, query).
    """

    # Cache lookup
    cached = get_cached_location(query)
    if cached:
        lat, lon = cached
        log.info(f"Cache Hit: Found {query} in database.")
        return lat, lon, query

    # API lookup
    log.info(f"Cache Miss: Querying API for {query}..")
    geolocator = Nominatim(user_agent="geo_distance_app")
    location = geolocator.geocode(query)

    # Fuzzy matching fallback
    if not location:
        corrected = find_closest_match(query)
        if corrected:
            log.info(f"Typo detected: Retrying with {corrected}")
            location = geolocator.geocode(corrected)
            query = corrected

    # Save to cache if found
    if location:
        save_location(query, location.latitude, location.longitude)
        return location.latitude, location.longitude, query

    # Not found
    return None, None, query
