from prdlint.parser import parse_headings


def test_parse_headings_returns_level_title_and_line():
    text = "# Title\n\nSome text\n## Problem\n"
    assert parse_headings(text) == [(1, "Title", 1), (2, "Problem", 4)]


def test_parse_headings_requires_space_after_hashes():
    assert parse_headings("#hashtag\n") == []


def test_parse_headings_ignores_fences_and_preserves_line_numbers():
    text = (
        "# Title\n~~~~ example\n# Hidden\n~~~\n## Still hidden\n"
        "```\n# Also hidden\n~~~~\n## Problem\n"
    )
    assert parse_headings(text) == [(1, "Title", 1), (2, "Problem", 9)]


def test_parse_headings_ignores_unclosed_backtick_fences():
    text = "# Title\n   ```python\n# Hidden\n``` extra\n## Still hidden\n"
    assert parse_headings(text) == [(1, "Title", 1)]
