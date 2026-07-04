import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    """Load report.json."""
    assert REPORT_PATH.exists(), "report.json was not created"
    with REPORT_PATH.open("r") as f:
        return json.load(f)


def test_report_exists():
    """Success Criterion: report.json is created."""
    assert REPORT_PATH.exists(), "report.json was not created"


def test_total_requests():
    """Success Criterion: total_requests is correct."""
    report = load_report()
    assert "total_requests" in report, "Missing total_requests"
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success Criterion: unique_ips is correct."""
    report = load_report()
    assert "unique_ips" in report, "Missing unique_ips"
    assert report["unique_ips"] == 3


def test_top_path():
    """Success Criterion: top_path is the most frequently requested path."""
    report = load_report()
    assert "top_path" in report, "Missing top_path"
    assert report["top_path"] == "/index.html"