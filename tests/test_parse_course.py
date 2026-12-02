import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import parse_course

ROOT = Path(__file__).resolve().parent.parent
FIXTURES_DIR = ROOT / "tests" / "fixtures" / "course_pages"
SUBJECT_PAGES = [
    pytest.param(path, id=f"{directory.name}/{path.stem}")
    for directory in (FIXTURES_DIR, ROOT / "pages")
    for path in sorted(directory.glob("*.html"))
]
GOLDEN = json.loads((ROOT / "tests" / "golden.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("entry", GOLDEN["courses"], ids=lambda e: e["code"])
def test_golden_course(entry):
    html = (FIXTURES_DIR / f"{entry['subject_file']}.html").read_text(encoding="utf-8")
    by_code = {
        course["code"]: course
        for course in parse_course.parse_subject_page(html)
        if course["parse_status"] == "ok"
    }
    course = by_code.get(entry["code"])
    assert course is not None, f"{entry['code']} not found in {entry['subject_file']}.html"

    for field, expected in entry["expect"].items():
        actual = course.get(field)
        assert actual == expected, (
            f"{entry['code']}.{field}: expected {expected!r}, got {actual!r}"
        )


@pytest.mark.parametrize("page", SUBJECT_PAGES)
def test_every_course_block_parses(page):
    """No course silently dropped: one parsed course per <h3> heading in the page."""
    html = page.read_text(encoding="utf-8")
    h3_count = len(re.findall(r"<h3>", html))
    courses = parse_course.parse_subject_page(html)
    assert len(courses) == h3_count, (
        f"{page.name}: {h3_count} <h3> tags but only {len(courses)} courses parsed"
    )


@pytest.mark.parametrize("page", SUBJECT_PAGES)
def test_no_empty_required_fields(page):
    html = page.read_text(encoding="utf-8")
    for c in parse_course.parse_subject_page(html):
        if c["parse_status"] != "ok":
            # A course whose heading didn't match the expected shape must still
            # be visible (not silently dropped), carrying the raw text instead.
            assert c["raw_block_snippet"], f"failed block with no raw text: {c}"
            continue
        # Description can legitimately be empty (e.g. some directed-reading/
        # independent-study courses have no prose at all in the source, only
        # Credits + Repeatable/Restrictions) -- only subject/number/title are
        # guaranteed present.
        assert c["subject"] and c["number"], f"missing subject/number: {c}"
        assert c["title"], f"missing title for {c['code']}"
