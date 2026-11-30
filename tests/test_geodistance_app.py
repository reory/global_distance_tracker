import pytest  # noqa
from unittest.mock import MagicMock
from geo_distance_app import GeoDistanceApp
from typing import Any, cast


@pytest.fixture(autouse=True)
def mock_geodistance_app_init(monkeypatch):
    """
    Prevents GeoDistanceApp from calling super().__init__() (Tkinter/CustomTkinter),
    bypassing GUI thread hangs and Tkinter attribute recursion errors.
    """

    def fake_init(self, *args, **kwargs):
        """Create a mock application instance."""

        # Plain data attributes
        self.route_points = []
        self.route_names = []
        
        # UI mocks to prevent RecursionError across all tests
        self.map_view = MagicMock()
        self.lab_km = MagicMock()
        self.lab_miles = MagicMock()
        self.btn_add = MagicMock()
        self.search_combo = MagicMock()
        self.speed_entry = MagicMock()
        self.theme_switch = MagicMock()          # new
        self.appearance_mode = "Light"

    monkeypatch.setattr(GeoDistanceApp, "__init__", fake_init)

def test_on_theme_toggle_to_dark(monkeypatch):
    """Test switching to dark mode."""

    app = cast(Any, GeoDistanceApp())
    app.theme_switch.get.return_value = 1  # switch on = Dark

    calls = {}
    monkeypatch.setattr(
        "geo_distance_app.theme_service.apply_mode",
        lambda m: calls.setdefault("applied", m),
    )
    monkeypatch.setattr(
        "geo_distance_app.theme_service.save_mode",
        lambda m: calls.setdefault("saved", m),
    )

    app.on_theme_toggle()

    assert app.appearance_mode == "Dark"
    assert calls["applied"] == "Dark"
    assert calls["saved"] == "Dark"


def test_on_theme_toggle_to_light(monkeypatch):
    """Test switching to light mode."""

    app = cast(Any, GeoDistanceApp())
    app.theme_switch.get.return_value = 0  # switch off = Light

    monkeypatch.setattr("geo_distance_app.theme_service.apply_mode", lambda m: None)
    monkeypatch.setattr("geo_distance_app.theme_service.save_mode", lambda m: None)

    app.on_theme_toggle()

    assert app.appearance_mode == "Light"


def test_app_initialises():
    """Test application initialisation."""

    app = cast(Any, GeoDistanceApp())
    assert app.route_points == []
    assert app.route_names == []


def test_parse_speed_variations(monkeypatch):
    """Test speed parsing variations."""

    app = cast(Any, GeoDistanceApp())
    
    # Valid positive float
    app.speed_entry.get.return_value = " 65.5 "
    assert app._parse_speed() == 65.5

    # Negative number
    app.speed_entry.get.return_value = "-50"
    assert app._parse_speed() == 0.0

    # Non-numeric text
    app.speed_entry.get.return_value = "fast"
    assert app._parse_speed() == 0.0


def test_clear_route():
    """Test clearing the current route."""

    app = cast(Any, GeoDistanceApp())
    
    app.route_points = [[1, 2], [3, 4]]
    app.route_names = ["A", "B"]

    app.clear_route()

    # Verify state updates
    assert app.route_points == []
    assert app.route_names == []
    assert app.map_view.clear_map.called
    app.lab_km.configure.assert_called()


def test_remove_last():
    """Test removing the last waypoint."""

    class DummyApp:
        """Minimal application stub for testing."""

        route_points: list[list[int]]
        route_names: list[str]
        map_view: MagicMock
        lab_km: MagicMock

    app = DummyApp()
    app.route_points = [[1, 2], [3, 4]]
    app.route_names = ["A", "B"]
    app.map_view = MagicMock()
    app.lab_km = MagicMock()

    GeoDistanceApp.remove_last(app)

    assert app.route_points == [[1, 2]]
    assert app.route_names == ["A"]
    app.map_view.clear_map.assert_called_once()


def test_add_waypoint_empty_query():
    """Test adding an empty waypoint."""

    app = cast(Any, GeoDistanceApp())
    app.search_combo.get.return_value = ""

    app.add_waypoint()

    app.btn_add.configure.assert_not_called()


def test_process_search_result_none():
    """Test processing an empty search result."""

    app = cast(Any, GeoDistanceApp())

    app.process_search_result(None, "Nowhere")

    app.btn_add.configure.assert_called()


def test_update_ui_invalid_speed():
    """Test UI updates with invalid speed."""

    app = cast(Any, GeoDistanceApp())
    app.route_points = [[0, 0], [1, 1]]
    app.speed_entry.get.return_value = "abc"  # invalid

    app.update_ui()

    assert "N/A" in app.lab_km.configure.call_args[1]["text"]


def test_remove_last_empty():
    """Test removing a waypoint from an empty route."""

    app = cast(Any, GeoDistanceApp())
    app.route_points = []
    app.route_names = []

    app.remove_last()  # Should not crash


def test_export_pdf_no_route():
    """Test PDF export without a route."""

    app = cast(Any, GeoDistanceApp())
    app.route_points = []
    app.export_to_pdf()  # Should return silently


def test_export_pdf_cancel(monkeypatch):
    """Test PDF export cancellation."""

    app = cast(Any, GeoDistanceApp())
    app.route_points = [[1, 2], [3, 4]]

    monkeypatch.setattr("tkinter.filedialog.asksaveasfilename", lambda **k: "")

    app.export_to_pdf()  # Should return early


def test_export_pdf_success(monkeypatch, tmp_path):
    """Test successful PDF export."""

    app = cast(Any, GeoDistanceApp())
    app.route_points = [[1, 2], [3, 4]]
    app.route_names = ["A", "B"]

    monkeypatch.setattr(
        "tkinter.filedialog.asksaveasfilename", lambda **k: str(tmp_path / "x.pdf")
    )

    app.speed_entry.get.return_value = "100"

    called = {}

    def fake_export(**kwargs):
        """Track PDF export calls."""

        called["ok"] = True

    monkeypatch.setattr("geo_distance_app.export_route_pdf", fake_export)

    app.export_to_pdf()

    assert called.get("ok") is True