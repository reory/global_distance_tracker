import pytest  # noqa
from services.location import Location


def test_location_model():
    loc = Location(10, 20)
    assert loc.latitude == 10
    assert loc.longitude == 20
