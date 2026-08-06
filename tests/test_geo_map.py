import pytest  # noqa
from unittest.mock import patch
from geo_map import GeoMap


def test_map_add_marker():
    m = GeoMap(None)
    with patch.object(m, "set_marker") as mock:
        m.add_marker_at(10, 20, "Test")
        mock.assert_called_once()


def test_map_draw_route():
    m = GeoMap(None)
    with patch.object(m, "set_path") as mock:
        m.draw_route([(1, 2), (3, 4)])
        mock.assert_called_once()
