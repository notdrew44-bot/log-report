import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    assert REPORT.exists(), "no /app/report.json found"
    with open(REPORT) as f:
        return json.load(f)


def test_report_is_valid_json():
    # Criterion 1: the report is written to /app/report.json as valid JSON.
    _load()


def test_total_requests():
    # Criterion 2: total_requests equals the number of log lines (6).
    assert _load()["total_requests"] == 6


def test_unique_ips():
    # Criterion 3: unique_ips equals the number of distinct client IPs (3).
    assert _load()["unique_ips"] == 3


def test_top_path():
    # Criterion 4: top_path is the most frequently requested path (/index.html).
    assert _load()["top_path"] == "/index.html"