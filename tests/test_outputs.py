import json
from pathlib import Path


def load_report():
    report = Path("/app/report.json")
    assert report.exists(), "report.json not found"

    with report.open() as f:
        return json.load(f)


def test_report_has_expected_keys():
    data = load_report()

    assert "total_requests" in data
    assert "unique_ips" in data
    assert "top_path" in data


def test_report_values():
    data = load_report()

    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"