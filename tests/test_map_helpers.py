import pytest  # noqa
from services.map_helpers import redraw_markers


def test_redraw_markers_runs(mocker):
    map_view = mocker.Mock()
    redraw_markers(map_view, [[1, 2], [3, 4]])
    map_view.clear_map.assert_called_once()
