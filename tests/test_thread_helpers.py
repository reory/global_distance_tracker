import pytest  # noqa
from services.thread_helpers import run_in_thread


def test_run_in_thread_starts_thread(mocker):
    """Test starting a background thread."""

    mock_thread = mocker.patch("threading.Thread")
    run_in_thread(lambda: None)
    mock_thread.return_value.start.assert_called_once()
