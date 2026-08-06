def redraw_markers(map_view, points):

    map_view.clear_map()
    for i, pt in enumerate(points):
        map_view.add_marker_at(pt[0], pt[1], f"Stop {i + 1}")
