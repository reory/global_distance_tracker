# 🌍 Global Distance Tracker

![Last Commit](https://img.shields.io/github/last-commit/reory/global_distance_tracker?cacheSeconds=60)
![Repo Size](https://img.shields.io/github/repo-size/reory/global_distance_tracker?cacheSeconds=60)
![License](https://img.shields.io/badge/License-MIT-green)

[![geopy](https://img.shields.io/badge/geopy-2.4.1-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://pypi.org/project/geopy/)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-FFCC00?style=for-the-badge)

A modular desktop application built with Python and **CustomTkinter** for mapping geographic routes, calculating accurate multi-point distances via the Haversine formula, estimating travel times, and generating downloadable PDF reports.

---

## 📸 Screenshots

- Waypoints
![](screenshots/globaldashboard1.png)
- Waypoints with distance and time taken to travel between them
![](screenshots/globaldashboard2.png)
- Export PDF feature for further analysis
![](screenshots/globaldashboard3.png)
- Modern Dark Theme
![](screenshots/globaldashboarddarkmode.png)

---

## 🚀 Features

* **Interactive Map Interface:** Visual map rendering and marker placement powered by `tkintermapview`.
* **Asynchronous Geocoding:** Search locations dynamically with automatic thread offloading to prevent UI freezes during API calls.
* **Location Caching & Typo Correction:** Caches geocoded locations via `shelve` and provides fuzzy string matching via `difflib` to correct misspellings.
* **Route Distance & Time Calculations:** Calculates total great-circle route mileage across multiple stops using vector math and calculates time estimates based on target speeds.
* **PDF Report Generation:** Export clean, formatted PDF summaries of route itineraries and performance statistics using ReportLab.
* **Robust Logging:** Full logging configuration powered by `loguru`, featuring file rotation and structured console formatting.

---

## 📁 Project Architecture

```text
geo_distance_tracker/
├── services/
│   ├── cache_service.py     # Cache normalization and typo resolution
│   ├── geocoder_service.py  # Nominatim geocoding API integration
│   ├── location.py          # Data container for geographic coordinates
│   ├── map_helpers.py       # Helper functions for UI marker updates
│   ├── pdf_service.py       # ReportLab canvas builder for PDF exports
│   ├── route_service.py     # Haversine distance & travel time functions
│   ├── thread_helpers.py    # Thread execution helpers for background tasks
│   └── ui_helpers.py        # UI component state refresh utilities
├── tests/                   # Pytest suite covering services, map, and UI handlers
├── cache_manager.py         # Low-level persistent shelf database interface
├── geo_distance_app.py      # Main CustomTkinter application window
├── geo_map.py               # Custom map component wrapper
├── logger_config.py         # Loguru configuration and execution decorators
├── pytest.ini               # Pytest configuration and coverage targets
└── requirements.txt         # Project dependencies
```

---

## ⚙️ Installation & Setup

### Prerequisites
Ensure you have Python 3.10 or higher installed.

### Clone the Repository
```bash
git clone [https://github.com/your-username/geo_distance_tracker.git](https://github.com/your-username/geo_distance_tracker.git)
cd geo_distance_tracker
```
### Set Up a Virtual EnvironmentBash# macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows (PowerShell)
```bash
python -m venv .venv
venv\Scripts\Activate.ps1
```
### Install Dependencies
```Bash
pip install -r requirements.txt
```

---

## 🖥️ Running the Application
Launch the main application by running:
```Bash
python geo_distance_app.py
```
### Quick Start Guide:
- Type a city name in the search box (e.g., "London" or "Paris") and click Add Waypoint.  
- Add two or more waypoints to build your itinerary.
- (Optional) Enter your target Cruise Speed (mph).
- Click Calculate Route to draw the route line and compute total distance and travel duration.
- Click Export PDF Report to generate a downloadable PDF summary.

---

## 🧪 Running Tests & Coverage
The project uses pytest with `pytest-cov` for testing and coverage reporting.

- Execute all unit tests:
```Bash
pytest
```
- Run tests with verbose output:
```Bash
pytest -vv
```
- An HTML coverage report will automatically be generated in htmlcov/index.html as configured in pytest.ini.

---

## 🛣️ Roadmap Features
- [x] **Dark / Light Mode Theme ToggleGoal:**
Add a toggle control using customtkinter.set_appearance_mode("dark" | "light").  Impact: Provides customizable visual themes matching desktop system preferences.
- [ ] **Carbon Footprint TrackerGoal:** 
Compute estimated $CO_2$ emissions based on total route miles across different transit modes (car, plane, train).  Impact: Gives users sustainability metrics for environmental reporting.
- [ ] **Fuel & Travel Budget CalculatorGoal:** Calculate estimated fuel consumption based on distance, vehicle MPG/KMPL, and local fuel prices. Impact: Extends the app from a simple distance tracker into a full travel planning utility.
- [ ] **Saved Routes Manager ("Super-Save")Goal:** 
Save complete route collections (names, coordinates, speed settings, calculated distances) into a local `SQLite` or `JSON` database. Impact: Enables users to load, edit, and export previously planned trips without re-geocoding.
- [ ] **Interactive Waypoint Reordering & Drag-and-DropGoal:** 
Allow users to reorder existing waypoints in the left control panel without needing to clear and re-enter them. Impact: Enhances UI flexibility when organizing multi-city itineraries.
- [ ] **Airport Code Lookup & Direct IATA RoutingGoal:**
Support 3-letter IATA airport codes (e.g., LHR, JFK, CDG) in the search bar alongside city names.  Impact: Enables rapid point-to-point flight distance tracking for aviation itineraries.
- [ ] **Live Weather & Destination Time SummaryGoal:** 
Fetch local weather forecasts and time-zone clocks for each waypoint via open APIs (e.g., `Open-Meteo`).Impact: Displays real-time operational context for planned destination stops.  
- [ ] **Rust High-Speed Haversine Module:** 
Replace numpy-based segment processing in services/route_service.py with a compiled Rust extension (PyO3 + maturin).  Impact: Delivers 50x–100x faster distance calculations for large coordinate arrays while reducing memory overhead.

---

* **Built by Roy Peters** 😊
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Roy%20Peters-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/roy-p-74980b382/)
  
 



