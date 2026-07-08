import json
from pathlib import Path

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_exists():
    assert Path("/app/report.json").exists(), "report.json not found"


def test_report_contents():
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report == EXPECTED