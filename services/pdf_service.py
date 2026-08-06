from datetime import datetime, timezone

from reportlab.pdfgen import canvas


def export_route_pdf(file_path, route_names, route_points, total_dist, speed):
    """
    Generate a PDF report for the route.
    This function is UI-agnostic and receives all data as arguments.
    """

    # Compute time estimate
    time_est = (total_dist / speed) if speed > 0 else 0

    c = canvas.Canvas(file_path)

    # Header
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, 800, "Global Distance Tracker")
    c.setFont("Helvetica", 12)
    c.drawString(
        50,
        780,
        f"Report Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}",
    )
    c.line(50, 770, 550, 770)

    # Itinerary
    y = 740
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Route Itinerary:")
    y -= 30

    c.setFont("Helvetica", 12)
    for name, point in zip(route_names, route_points):
        c.drawString(70, y, f"• {name} ({point[0]:.2f}, {point[1]:.2f})")
        y -= 25

    # Stats
    y -= 20
    c.line(50, y, 550, y)
    y -= 25
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, f"Total Distance: {total_dist:,.2f} miles")
    c.drawString(50, y - 20, f"Cruise Speed: {speed if speed > 0 else 'N/A'} mph")
    c.drawString(50, y - 40, f"Est. Travel Time: {time_est:.1f} hours")

    c.save()
