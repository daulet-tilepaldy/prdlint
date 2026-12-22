from prdlint.findings import Finding, sort_findings
from prdlint.parser import parse_headings


def measurable_sections(text):
    """Look for a digit in the section body or after a heading like 'Goals:'."""
    lines = text.splitlines()
    headings = parse_headings(text)
    for index, (level, title, line) in enumerate(headings):
        label, _, inline = title.partition(":")
        name = label.strip().capitalize()
        if name not in ("Goals", "Metrics"):
            continue

        # A subsection belongs to its parent until a peer or higher heading.
        end = len(lines)
        for i in range(index + 1, len(headings)):
            next_level, _, next_line = headings[i]
            if next_level <= level:
                end = next_line - 1
                break

        # The one-based heading number is also the first body line's index.
        body = "\n".join(lines[line:end])
        if not any(char.isdigit() for char in inline + body):
            yield Finding("WARN", f"{name} section has no number", line)


RULES = [measurable_sections]


def lint(text, rules=None):
    if rules is None:
        rules = RULES
    findings = []
    for rule in rules:
        findings.extend(rule(text))
    return sort_findings(findings)
