from pathlib import Path

from prdlint.cli import main
from prdlint.findings import Finding

EXAMPLES = Path(__file__).parent.parent / "examples"
FULL_PRD = "# Title\n## Problem\n## Goals\nReduce searches by 30%.\n## Scope\n## Acceptance criteria\n"


def test_main_prints_headings(tmp_path, capsys):
    prd = tmp_path / "prd.md"
    prd.write_text("# Title\n## Problem\n", encoding="utf-8")
    assert main(["--headings", str(prd)]) == 0
    out = capsys.readouterr().out
    assert "1: # Title" in out
    assert "2: ## Problem" in out


def test_main_returns_2_for_missing_file(tmp_path, capsys):
    assert main([str(tmp_path / "nope.md")]) == 2
    assert "not found" in capsys.readouterr().err


def test_main_returns_0_and_prints_summary_without_findings(tmp_path, capsys):
    prd = tmp_path / "prd.md"
    prd.write_text(FULL_PRD, encoding="utf-8")
    assert main([str(prd)]) == 0
    assert "0 errors, 0 warnings" in capsys.readouterr().out


def test_main_reports_missing_sections_with_exit_code_1(tmp_path, capsys):
    prd = tmp_path / "prd.md"
    prd.write_text("# Title\n## Problem\n", encoding="utf-8")
    assert main([str(prd)]) == 1
    out = capsys.readouterr().out
    assert 'ERROR missing required section "Scope"' in out
    assert "3 errors, 0 warnings" in out


def test_sample_prd_has_no_findings(capsys):
    assert main([str(EXAMPLES / "sample-prd.md")]) == 0
    assert "0 errors, 0 warnings" in capsys.readouterr().out


def test_main_returns_1_and_prints_findings_for_errors(tmp_path, capsys, monkeypatch):
    prd = tmp_path / "prd.md"
    prd.write_text("# Title\n", encoding="utf-8")
    monkeypatch.setattr("prdlint.linter.RULES", [lambda text: [Finding("ERROR", "boom", 1)]])
    assert main([str(prd)]) == 1
    out = capsys.readouterr().out
    assert "line 1: ERROR boom" in out
    assert "1 error, 0 warnings" in out


def test_main_returns_0_for_warnings_only(tmp_path, monkeypatch):
    prd = tmp_path / "prd.md"
    prd.write_text("# Title\n", encoding="utf-8")
    monkeypatch.setattr("prdlint.linter.RULES", [lambda text: [Finding("WARN", "hmm", 1)]])
    assert main([str(prd)]) == 0


def test_main_warns_about_goals_without_number_and_still_returns_0(tmp_path, capsys):
    prd = tmp_path / "prd.md"
    prd.write_text(
        "# Title\n## Problem\n## Goals\nMake it better.\n## Scope\n## Acceptance criteria\n",
        encoding="utf-8",
    )
    assert main([str(prd)]) == 0
    out = capsys.readouterr().out
    assert 'line 3: WARN section "Goals" has no number' in out
    assert "0 errors, 1 warning" in out
