"""The project checks itself: a type or style mistake anywhere in src/ fails these tests."""
import pytest

from qualitygate.checks import ROOT, Finding, run_mypy, run_ruff, summary


@pytest.fixture(scope="module")
def mypy_findings() -> list[Finding]:
    """Run mypy ONCE for this whole file: the fixture is `scope="module"`, so every test shares the result."""
    return run_mypy(["src/ledger", "src/qualitygate", "samples/good.py", "samples/bad_types.py"])


@pytest.fixture(scope="module")
def ruff_findings() -> list[Finding]:
    return run_ruff(["src", "tests", "samples/good.py", "samples/bad_style.py"])


def codes(findings: list[Finding], prefix: str) -> list[tuple[int, str]]:
    return [(f.line, f.code) for f in findings if f.path.startswith(prefix)]


def test_the_ledger_passes_mypy_strict(mypy_findings: list[Finding]) -> None:
    assert summary([f for f in mypy_findings if f.path.startswith("src/")]) == []


def test_the_good_sample_passes_mypy(mypy_findings: list[Finding]) -> None:
    assert codes(mypy_findings, "samples/good.py") == []


def test_the_bad_sample_has_exactly_the_six_planned_mistakes(mypy_findings: list[Finding]) -> None:
    assert codes(mypy_findings, "samples/bad_types.py") == [
        (10, "return-value"),       # returns an int where a str was promised
        (19, "union-attr"),         # .upper() on `str | None`
        (23, "arg-type"),           # a list of str where list[int] is needed
        (24, "assignment"),         # a date stored in an int variable
        (25, "attr-defined"),       # str has no .append
        (26, "call-arg"),           # a missing argument
    ]


def test_the_source_and_tests_pass_ruff(ruff_findings: list[Finding]) -> None:
    assert summary([f for f in ruff_findings if f.path.startswith(("src/", "tests/"))]) == []


def test_the_good_sample_passes_ruff(ruff_findings: list[Finding]) -> None:
    assert codes(ruff_findings, "samples/good.py") == []


def test_the_bad_style_sample_is_caught(ruff_findings: list[Finding]) -> None:
    found = {code for _, code in codes(ruff_findings, "samples/bad_style.py")}
    assert {"F401", "F403", "F841", "B006", "E711"} <= found


def test_findings_are_sorted_and_carry_the_tool_name(
    mypy_findings: list[Finding], ruff_findings: list[Finding]
) -> None:
    assert mypy_findings == sorted(mypy_findings)
    assert {f.tool for f in mypy_findings} == {"mypy"}
    assert {f.tool for f in ruff_findings} == {"ruff"}


def test_summary_format() -> None:
    assert summary([Finding("mypy", "a/b.py", 7, "arg-type", "words that differ by version")]) == ["a/b.py:7 arg-type"]


def test_the_project_root_has_the_settings() -> None:
    assert (ROOT / "pyproject.toml").is_file()
    assert (ROOT / "samples" / "bad_types.py").is_file()
