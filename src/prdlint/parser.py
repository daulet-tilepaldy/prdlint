import re

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def parse_headings(text):
    headings = []
    fence = None
    for number, line in enumerate(text.splitlines(), start=1):
        marker = FENCE.match(line)
        if marker:
            run, tail = marker.groups()
            if fence is None:
                if run[0] == "~" or "`" not in tail:
                    fence = run
                    continue
            elif run[0] == fence[0] and len(run) >= len(fence) and not tail.strip(" \t"):
                fence = None
                continue
        if fence is not None:
            continue
        match = HEADING.match(line)
        if match:
            headings.append((len(match.group(1)), match.group(2), number))
    return headings
