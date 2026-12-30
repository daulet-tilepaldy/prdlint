from prdlint.findings import Finding
from prdlint.rules import check_required_sections

FULL = """# Title
## Problem
## Goals
## Scope
## Acceptance criteria
"""


def test_required_sections_all_present():
    assert check_required_sections(FULL) == []


def test_required_sections_is_case_insensitive():
    assert check_required_sections(FULL.replace("Problem", "PROBLEM")) == []


def test_required_sections_reports_each_missing_section():
    text = "# Title\n## Problem\n## Goals\n"
    assert check_required_sections(text) == [
        Finding("ERROR", 'missing required section "Scope"'),
        Finding("ERROR", 'missing required section "Acceptance criteria"'),
    ]
