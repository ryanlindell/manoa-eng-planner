import json
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "audit_prereq_risk.py"


def test_checked_in_catalog_matches_prerequisite_goldens():
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--check"], capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr
    assert "prerequisite goldens" in result.stdout


@pytest.mark.parametrize(
    ("field", "message"),
    [
        ("prereq_tree", "ANSC 687: prereq_tree"),
        ("prereq_raw", "ANSC 687: prereq_raw"),
        ("prereq_parse_status", "ANSC 687: prereq_parse_status"),
        ("parse_status", "ANSC 687: missing parsed course"),
    ],
)
def test_golden_mismatch_exits_nonzero(tmp_path, field, message):
    source = tmp_path / "courses.jsonl"
    with (ROOT / "data" / "courses.jsonl").open(encoding="utf-8") as catalog:
        courses = [json.loads(line) for line in catalog]
    course = next(course for course in courses if course["code"] == "ANSC 687")
    course[field] = None
    source.write_text(
        "".join(json.dumps(course) + "\n" for course in courses), encoding="utf-8"
    )

    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--check", "--courses", str(source)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert message in result.stderr
