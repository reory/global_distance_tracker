
import tkintermapview

LIGHT_TILE_SERVER = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/"
    "World_Street_Map/MapServer/tile/{z}/{y}/{x}"
)
DARK_TILE_SERVER = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/"
    "Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}"
)

class GeoMap(tkintermapview.TkinterMapView):
    """Interactive map for route visualization."""

    def __init__(self, master, **kwargs):
        """Initialise the map widget."""

        # Use TkinterMapView directly here
        super().__init__(master, **kwargs)

        self.markers = []
        self.path = None

        # Set the initial world view.
        self.set_position(20.0, 0.0)
        self.set_zoom(2)
    

    def set_theme(self, mode: str):
        """Switch the basemap tiles to match light/dark mode."""

        if mode.lower() == "dark":
            self.set_tile_server(DARK_TILE_SERVER, max_zoom=20)
        else:
            self.set_tile_server(LIGHT_TILE_SERVER, max_zoom=20)


    def add_marker_at(self, lat: float, lon: float, label: str):
        """Adds a pin and centres the map on it"""

        marker = self.set_marker(lat, lon, text=label)
        self.markers.append(marker)
        self.set_position(lat, lon)


    def draw_route(self, coordinates: list[tuple[float, float]]):
        """Draws a connecting line between all the coordinates"""

        if self.path:
            self.path.delete()
        if len(coordinates) > 1:
            self.path = self.set_path(coordinates)


    def clear_map(self):
        """Removes all markers and lines from the map"""

        for marker in self.markers:
            marker.delete()
        self.markers = []
        if self.path:
            self.path.delete()
            self.path = None
