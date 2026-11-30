from tkinter import filedialog

import customtkinter as ctk
import logger_config
from geo_map import GeoMap
from logger_config import catch_logger, get_logger, log_execution
from services import theme_service
from services.cache_service import get_history
from services.geocoder_service import geocode_query
from services.location import Location
from services.map_helpers import redraw_markers
from services.pdf_service import export_route_pdf
from services.route_service import estimate_time, haversine
from services.thread_helpers import run_in_thread
from services.ui_helpers import refresh_history_combo

logger_config.initialise_logging()
log = get_logger("GeoDistanceTracker")


class GeoDistanceApp(ctk.CTk):
    """Main application window for route mapping and distance calculation"""

    def __init__(self):
        """Initialise the distance tracker application."""

        super().__init__()
        self.title("Global Distance Tracker")
        self.geometry("1100x700")
        self.route_points = []
        self.route_names = []
        self.appearance_mode = theme_service.get_saved_mode()
        theme_service.apply_mode(self.appearance_mode)
        self.setup_ui()


    def setup_ui(self):
        """Build the UI layout"""

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Left Panel
        self.ctrl_frame = ctk.CTkFrame(self, width=250)
        self.ctrl_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        ctk.CTkLabel(
            self.ctrl_frame, text="🛣️ Route Input", font=("Arial", 20, "bold")
        ).pack(pady=20)

        # Theme switcher
        self.theme_switch = ctk.CTkSwitch(
            self.ctrl_frame, text="Dark Mode", command=self.on_theme_toggle
        )
        self.theme_switch.pack(pady=(0, 10))
        if self.appearance_mode.lower() == "dark":
            self.theme_switch.select()
        else:
            self.theme_switch.deselect()

        # Search box
        self.search_combo = ctk.CTkComboBox(
            self.ctrl_frame, 
            values=get_history()
        )
        self.search_combo.pack(pady=10, padx=20, fill="x")
        self.search_combo.set("")

        # Buttons
        self.btn_add = ctk.CTkButton(
            self.ctrl_frame,
            text="Add Waypoint",
            command=self.add_waypoint,
            fg_color="#03862f",
        )
        self.btn_add.pack(pady=10, padx=20, fill="x")

        self.speed_entry = ctk.CTkEntry(
            self.ctrl_frame, placeholder_text="Cruise Speed (mph)"
        )
        self.speed_entry.pack(pady=10, padx=20, fill="x")

        self.make_btn("Remove Last Stop", self.remove_last, "black")
        self.make_btn("Calculate Route", self.update_ui, "#4F8CF6")
        self.make_btn("Clear Route", self.clear_route, "#e74c3c")
        self.make_btn("Export PDF Report", self.export_to_pdf, "blue")

        # Instructions
        ctk.CTkLabel(
            self.ctrl_frame,
            text=(
                "1. Type City Name\n"
                "2. Add Waypoint\n"
                "3. Repeat\n"
                "4. Calculate\n"
                "5. Clear Route"
            ),
            font=("Arial", 11, "italic"),
            justify="left",
            text_color="gray",
        ).pack(pady=20, padx=20)

        # Map Panel
        self.map_view = GeoMap(self, corner_radius=15)
        self.map_view.set_theme(self.appearance_mode)
        self.map_view.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # Bottom Bar
        self.res_frame = ctk.CTkFrame(self, height=60)
        self.res_frame.grid(
            row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=(0, 10)
        )

        self.lab_km = ctk.CTkLabel(
            self.res_frame, text="Total: 0.0 miles", font=("Arial", 18, "bold")
        )
        self.lab_km.pack(side="left", padx=30)


    def make_btn(self, txt, cmd, color):
        """Create and pack a control button."""

        ctk.CTkButton(self.ctrl_frame, text=txt, command=cmd, fg_color=color).pack(
            pady=10, padx=20, fill="x"
        )


    def _parse_speed(self) -> float:
        """Parse and validate the target speed."""

        try:
            val = float(self.speed_entry.get().strip())
            return val if val > 0 else 0.0
        except ValueError:
            return 0.0


    @catch_logger
    def run_search(self, query):
        """Search for a location in the background."""

        lat, lon, corrected = geocode_query(query)
        location = Location(lat, lon) if lat is not None else None
        self.after(0, self.process_search_result, location, corrected)


    @log_execution
    def add_waypoint(self):
        """Add a waypoint from the search query."""
        
        query = self.search_combo.get()
        if not query:
            return

        self.btn_add.configure(state="disabled", text="Searching..")
        run_in_thread(self.run_search, query)


    @log_execution
    def process_search_result(self, location, query):
        """Process a geocoding search result."""

        if location:
            self.route_points.append([location.latitude, location.longitude])
            self.route_names.append(query.capitalize())
            self.map_view.add_marker_at(
                location.latitude, location.longitude, query.capitalize()
            )
            refresh_history_combo(self.search_combo)
        else:
            print(f"Could not find: {query}")

        self.btn_add.configure(state="normal", text="Add Waypoint")


    @log_execution
    def update_ui(self):
        """Update/Refresh the UI."""
        
        if len(self.route_points) < 2:
            return

        self.map_view.draw_route([tuple(p) for p in self.route_points])
        miles = haversine(self.route_points)
        speed = self._parse_speed()
        hours = estimate_time(miles, speed)
        time_str = f"{hours:.1f} hours" if hours else "N/A"

        self.lab_km.configure(text=f"Dist: {miles:,.2f} mi | Time: ~{time_str}")


    @log_execution
    def remove_last(self):
        """Remove the last route."""

        if not self.route_points:
            print("Nothing to remove!")
            return

        self.route_points.pop()
        self.route_names.pop()

        redraw_markers(self.map_view, self.route_points)

        if len(self.route_points) >= 2:
            self.update_ui()
        else:
            self.lab_km.configure(text="Total: (Pending Update in miles)")


    @log_execution
    def clear_route(self):
        """Clear the route/s"""

        self.route_points.clear()
        self.route_names.clear()
        self.map_view.clear_map()
        self.lab_km.configure(text="Total: 0.0 miles")


    @log_execution
    def on_theme_toggle(self):
        """Flip between light and dark mode and persist the choice."""

        self.appearance_mode = "Dark" if self.theme_switch.get() else "Light"
        theme_service.apply_mode(self.appearance_mode)
        theme_service.save_mode(self.appearance_mode)
        self.map_view.set_theme(self.appearance_mode)


    def export_to_pdf(self):
        """Export the current route to PDF."""

        if not self.route_points:
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")]
        )
        if not file_path:
            return

        speed = self._parse_speed()
        total_dist = haversine(self.route_points)

        export_route_pdf(
            file_path=file_path,
            route_names=self.route_names,
            route_points=self.route_points,
            total_dist=total_dist,
            speed=speed,
        )
        print("Report exported successfully.")


if __name__ == "__main__":
    GeoDistanceApp().mainloop()
