from prdlint.findings import Finding
from prdlint.linter import lint


def test_lint_without_rules_returns_no_findings():
    assert lint("# Title\n", rules=[]) == []


def test_measurable_sections_stop_at_peer_or_parent_headings():
    text = "# PRD v2\n## Goals\nImprove speed.\n## Scope\n12 users\n### Metrics\n# Phase 3"
    assert lint(text) == [
        Finding("WARN", "Goals section has no number", 2),
        Finding("WARN", "Metrics section has no number", 6),
    ]


def test_numbers_in_nested_sections_count_toward_the_parent():
    text = "## Goals\n### Latency\nUnder 200 ms\n## Metrics\nReach 99.9% uptime."
    assert lint(text) == []


def test_inline_targets_and_empty_repeated_sections():
    text = "## goals: Reduce latency by 30%\r\n## Goals: Improve speed\r\n## METRICS"
    assert lint(text) == [
        Finding("WARN", "Goals section has no number", 2),
        Finding("WARN", "Metrics section has no number", 3),
    ]


def test_other_headings_and_inline_mentions_do_not_require_numbers():
    assert lint("## Non-goals\nSee ## Metrics below.\n## Goals for later\n") == []


def test_lint_collects_findings_from_all_rules_in_line_order():
    def first(text):
        return [Finding("WARN", "late", 5)]

    def second(text):
        return [Finding("ERROR", "early", 2), Finding("ERROR", "document")]

    assert lint("x", rules=[first, second]) == [
        Finding("ERROR", "document"),
        Finding("ERROR", "early", 2),
        Finding("WARN", "late", 5),
    ]
