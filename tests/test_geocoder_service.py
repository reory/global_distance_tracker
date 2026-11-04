from unittest.mock import MagicMock, patch

from services.geocoder_service import geocode_query


def test_geocode_query_returns_tuple():
    """Test geocoding returns a result tuple."""

    _lat, _lon, q = geocode_query("London")
    assert isinstance(q, str)


@patch("services.geocoder_service.get_cached_location")
def test_geocode_cache_hit(mock_cache):
    """Test geocoding uses cached locations."""

    mock_cache.return_value = (10, 20)
    lat, lon, _q = geocode_query("London")
    assert (lat, lon) == (10, 20)


@patch("services.geocoder_service.get_cached_location", return_value=None)
@patch("services.geocoder_service.Nominatim")
def test_geocode_api_hit(mock_nom, _cache):
    """Test geocoding retrieves API results."""

    mock_geo = MagicMock()
    mock_geo.geocode.return_value.latitude = 10
    mock_geo.geocode.return_value.longitude = 20
    mock_nom.return_value = mock_geo

    lat, lon, _q = geocode_query("Paris")
    assert (lat, lon) == (10, 20)


@patch("services.geocoder_service.get_cached_location", return_value=None)
@patch("services.geocoder_service.find_closest_match", return_value="berlin")
@patch("services.geocoder_service.Nominatim")
def test_geocode_fuzzy_match(mock_nom, _match, _cache):
    """Test geocoding uses fuzzy matches."""

    mock_geo = MagicMock()
    mock_geo.geocode.return_value.latitude = 1
    mock_geo.geocode.return_value.longitude = 2
    mock_nom.return_value = mock_geo

    _lat, _lon, q = geocode_query("berlin")
    assert q == "berlin"
