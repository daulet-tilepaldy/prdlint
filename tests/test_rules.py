from prdlint.findings import Finding
from prdlint.rules import check_measurable_goals, check_required_sections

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


def test_goals_without_number_warns_on_the_heading_line():
    text = "# Title\n## Goals\nImprove speed.\n"
    assert check_measurable_goals(text) == [Finding("WARN", 'section "Goals" has no number', 2)]


def test_goals_with_number_is_fine():
    assert check_measurable_goals("## Goals\nReduce searches by 30%.\n") == []


def test_metrics_section_is_checked_case_insensitively():
    text = "## METRICS\nFaster.\n"
    assert check_measurable_goals(text) == [Finding("WARN", 'section "METRICS" has no number', 1)]


def test_number_in_nested_section_counts_for_the_parent():
    text = "## Goals\n### Latency\nUnder 200 ms\n## Scope\nText\n"
    assert check_measurable_goals(text) == []


def test_number_in_the_next_section_does_not_count():
    text = "## Goals\nImprove speed.\n## Scope\n12 users\n"
    assert check_measurable_goals(text) == [Finding("WARN", 'section "Goals" has no number', 1)]


def test_other_headings_are_ignored():
    assert check_measurable_goals("## Non-goals\nNothing.\n") == []
