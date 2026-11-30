import pytest  # noqa
from unittest.mock import patch
from geo_map import GeoMap, LIGHT_TILE_SERVER, DARK_TILE_SERVER


def test_map_add_marker():
    """Test map marker creation."""

    m = GeoMap(None)
    with patch.object(m, "set_marker") as mock:
        m.add_marker_at(10, 20, "Test")
        mock.assert_called_once()


def test_map_draw_route():
    """Test drawing a route on the map."""

    m = GeoMap(None)
    with patch.object(m, "set_path") as mock:
        m.draw_route([(1, 2), (3, 4)])
        mock.assert_called_once()


def test_set_theme_dark_uses_dark_tiles():
    """Test dark theme tile configuration."""

    m = GeoMap(None)
    with patch.object(m, "set_tile_server") as mock:
        m.set_theme("Dark")

        mock.assert_called_once()
        assert mock.call_args[0][0] == DARK_TILE_SERVER


def test_set_theme_light_uses_light_tiles():
    """Test light theme uses OpenStreetMap tiles."""

    m = GeoMap(None)
    with patch.object(m, "set_tile_server") as mock:
        m.set_theme("Light")

        mock.assert_called_once()
        assert mock.call_args[0][0] == LIGHT_TILE_SERVER
