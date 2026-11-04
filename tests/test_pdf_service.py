import pytest  # noqa
from services.pdf_service import export_route_pdf


def test_pdf_export_runs(tmp_path):
    """Test PDF export creates a file."""

    file = tmp_path / "report.pdf"
    export_route_pdf(
        file_path=str(file),
        route_names=["A", "B"],
        route_points=[[1, 2], [3, 4]],
        total_dist=10,
        speed=50,
    )
    assert file.exists()
