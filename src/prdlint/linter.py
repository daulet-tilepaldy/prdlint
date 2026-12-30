from prdlint.findings import sort_findings
from prdlint.rules import check_measurable_goals, check_required_sections

RULES = [check_required_sections, check_measurable_goals]


def lint(text, rules=None):
    if rules is None:
        rules = RULES
    findings = []
    for rule in rules:
        findings.extend(rule(text))
    return sort_findings(findings)
