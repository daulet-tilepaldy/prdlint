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
