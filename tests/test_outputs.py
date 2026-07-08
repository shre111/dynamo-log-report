import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    """Parse the agent's JSON report at /app/report.json."""
    return json.loads(REPORT.read_text())


def test_report_is_json_object():
    """Criterion 1: the report is saved as a JSON object at /app/report.json."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    assert isinstance(load_report(), dict), "report.json is not a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of requests in the log (6)."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    assert load_report()["top_path"] == "/index.html"
