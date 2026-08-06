# Database caching to speed up the map loading.

import shelve

DB_NAME = "location_cache"


def get_location(query):
    """Retrieve coordinates from the shelf if they exist."""

    with shelve.open(DB_NAME) as db:
        return db.get(query.lower())


def save_location(query, lat, lon):
    """Save the coordinates to the shelf."""

    with shelve.open(DB_NAME) as db:
        db[query.lower()] = (lat, lon)


def get_history():
    """Returns a list of all cities currently in the cache."""

    with shelve.open(DB_NAME) as db:
        return sorted(db.keys())
