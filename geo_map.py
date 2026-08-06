
import tkintermapview


class GeoMap(tkintermapview.TkinterMapView):
    def __init__(self, master, **kwargs):

        # Use TkinterMapView directly here
        super().__init__(master, **kwargs)

        self.markers = []
        self.path = None

        # Set a starting viewpoint (Center of the world)
        self.set_position(20.0, 0.0)
        self.set_zoom(2)

    def add_marker_at(self, lat: float, lon: float, label: str):
        """Adds a pin and centers the map on it"""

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
