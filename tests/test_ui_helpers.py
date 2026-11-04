import pytest  # noqa
from services.ui_helpers import refresh_history_combo


def test_refresh_history_combo_runs(mocker):
    """Test refreshing the search history combo."""

    combo = mocker.Mock()
    refresh_history_combo(combo)
    combo.set.assert_called()
