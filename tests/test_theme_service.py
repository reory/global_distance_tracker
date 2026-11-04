import pytest  # noqa
from unittest.mock import patch, MagicMock

from services import theme_service


@patch("services.theme_service.shelve.open")
def test_get_saved_mode_returns_stored_value(mock_shelve_open):
    """Test retrieving a saved theme mode."""

    mock_db = MagicMock()
    mock_db.get.return_value = "Dark"
    mock_shelve_open.return_value.__enter__.return_value = mock_db

    assert theme_service.get_saved_mode() == "Dark"


@patch("services.theme_service.ctk.get_appearance_mode", return_value="Light")
@patch("services.theme_service.shelve.open")
def test_get_saved_mode_falls_back_to_system_default(mock_shelve_open, mock_get_mode):
    """Test fallback to the system theme mode."""

    mock_db = MagicMock()
    mock_db.get.side_effect = lambda key, default: default
    mock_shelve_open.return_value.__enter__.return_value = mock_db

    assert theme_service.get_saved_mode() == "Light"


@patch("services.theme_service.shelve.open")
def test_save_mode_writes_to_db(mock_shelve_open):
    """Test saving a theme mode."""

    mock_db = MagicMock()
    mock_shelve_open.return_value.__enter__.return_value = mock_db

    theme_service.save_mode("Dark")

    mock_db.__setitem__.assert_called_with("appearance_mode", "Dark")


@patch("services.theme_service.ctk.set_appearance_mode")
def test_apply_mode_calls_customtkinter(mock_set_mode):
    """Test applying a theme mode."""

    theme_service.apply_mode("Dark")
    mock_set_mode.assert_called_once_with("Dark")


def test_save_and_get_roundtrip(tmp_path, monkeypatch):
    """Integration-style: real shelve file, no mocking."""
    
    monkeypatch.setattr(theme_service, "SETTINGS_DB", str(tmp_path / "settings_test"))

    theme_service.save_mode("Dark")

    assert theme_service.get_saved_mode() == "Dark"