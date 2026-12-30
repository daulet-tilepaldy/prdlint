from prdlint.findings import Finding
from prdlint.parser import parse_headings

REQUIRED_SECTIONS = ["Problem", "Goals", "Scope", "Acceptance criteria"]


def check_required_sections(text):
    titles = {title.strip().lower() for _, title, _ in parse_headings(text)}
    return [
        Finding("ERROR", f'missing required section "{name}"')
        for name in REQUIRED_SECTIONS
        if name.lower() not in titles
    ]


MEASURABLE_SECTIONS = {"goals", "metrics"}


def check_measurable_goals(text):
    lines = text.splitlines()
    headings = parse_headings(text)
    findings = []
    for index, (level, title, line) in enumerate(headings):
        if title.strip().lower() not in MEASURABLE_SECTIONS:
            continue
        end = len(lines)
        for next_level, _, next_line in headings[index + 1:]:
            if next_level <= level:
                end = next_line - 1
                break
        body = "\n".join(lines[line:end])
        if not any(char.isdigit() for char in body):
            findings.append(Finding("WARN", f'section "{title.strip()}" has no number', line))
    return findings
