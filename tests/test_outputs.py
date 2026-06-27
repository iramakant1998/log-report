import json
from pathlib import Path


def load_report():
    with open("/app/report.json") as f:
        return json.load(f)


def test_report_exists():
    """Verify instruction: write the report to /app/report.json."""
    assert Path("/app/report.json").exists()


def test_total_requests():
    """Verify instruction: report total_requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verify instruction: report unique_ips."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verify instruction: report top_path."""
    report = load_report()
    assert report["top_path"] == "/index.html"