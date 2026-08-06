import numpy as np


def haversine(points: list[list[float]]) -> float:
    """
    Compute great-circle distance using the Haversine formula.
    `points` must be a list of [lat, lon] pairs.
    Returns total distance in miles.
    """

    if len(points) < 2:
        return 0.0

    # Convert to radians
    p = np.radians(points)

    # Differences between consecutive points
    d_lat = np.diff(p[:, 0])
    d_lon = np.diff(p[:, 1])

    # Haversine formula
    a = (
        np.sin(d_lat / 2) ** 2
        + np.cos(p[:-1, 0]) * np.cos(p[1:, 0]) * np.sin(d_lon / 2) ** 2
    )

    # Earth radius in miles
    r_miles = 3958.8

    # Sum segment distances
    return np.sum(2 * r_miles * np.arcsin(np.sqrt(a)))


def estimate_time(distance: float, speed: float) -> float | None:
    """
    Compute estimated travel time in hours.
    Returns None if speed is invalid or <= 0.
    """

    if speed and speed > 0:
        return distance / speed

    return None
