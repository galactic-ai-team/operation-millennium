"""Tests for om_lab.citation_check (Gate E e14q).

All git history here is a temporary fixture repo, never the real
history: the checker is run against docs the tests write into that
repo, so a passing test proves the tool, not the current docs.
The current docs are checked by running the tool itself (see the
e14q note), not by these tests.
"""

import shutil
import subprocess
from pathlib import Path

import pytest

from om_lab import citation_check as cc

pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")


def _git(repo: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
         "-c", "commit.gpgsign=false", "-C", str(repo), *args],
        check=True, capture_output=True, text=True,
    )
    return out.stdout.strip()


@pytest.fixture()
def repo(tmp_path: Path) -> dict[str, object]:
    """A temp repo with one commit, one PR #7 merge, and two real tests."""
    root = tmp_path / "repo"
    docs = root / "docs" / "phase4"
    tests = root / "lab" / "tests"
    docs.mkdir(parents=True)
    tests.mkdir(parents=True)
    (tests / "test_example.py").write_text(
        "def test_example_one():\n    pass\n\n\ndef test_example_two():\n    pass\n",
        encoding="utf-8",
    )
    (docs / "citation_allowlist.txt").write_text(
        "# Fixture allowlist.\n[hashes]\n# sha256 prefix, not a commit.\nae5de307\n[tests]\n",
        encoding="utf-8",
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "initial")
    head = _git(root, "rev-parse", "--short", "HEAD")
    _git(root, "checkout", "-qb", "feature")
    (root / "feature.txt").write_text("feature\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "feature work")
    _git(root, "checkout", "-q", "main")
    _git(root, "merge", "-q", "--no-ff", "-m", "Merge pull request #7 from test/feature", "feature")
    merge = _git(root, "rev-parse", "--short", "HEAD")
    assert _git(root, "log", "-1", "--format=%s") == "Merge pull request #7 from test/feature"
    return {"root": root, "docs": docs, "tests": tests, "head": head, "merge": merge}


def _check(repo: dict[str, object]) -> list[cc.Finding]:
    allowlist = cc.load_allowlist(Path(repo["docs"]) / "citation_allowlist.txt")
    return cc.check_docs(Path(repo["docs"]), Path(repo["root"]), Path(repo["tests"]), allowlist)


def _write_doc(repo: dict[str, object], name: str, text: str) -> None:
    (Path(repo["docs"]) / name).write_text(text, encoding="utf-8")


def _kinds(findings: list[cc.Finding]) -> list[str]:
    return sorted(f.kind for f in findings)


def test_good_doc_passes(repo: dict[str, object]) -> None:
    _write_doc(
        repo,
        "notes.md",
        f"Base: `dev` @ `{repo['head']}` (merge of PR #7).\n"
        f"Implemented in PR #7 (merge `{repo['merge']}`).\n"
        "Pinned by `test_example_one` and by the `test_example` module.\n",
    )
    assert _check(repo) == []
    assert cc.main(["--root", str(repo["root"])]) == 0


def test_bad_hash_reported(repo: dict[str, object]) -> None:
    _write_doc(repo, "notes.md", "Implemented in commit `deadbee`.\n")
    findings = _check(repo)
    assert _kinds(findings) == ["hash"]
    assert "deadbee" in findings[0].message
    assert cc.main(["--root", str(repo["root"])]) == 1


def test_mismatched_pr_merge_reported(repo: dict[str, object]) -> None:
    _write_doc(repo, "notes.md", f"Implemented in PR #8 (merge `{repo['merge']}`).\n")
    findings = _check(repo)
    assert _kinds(findings) == ["pr-merge"]
    assert "PR #8" in findings[0].message
    assert cc.main(["--root", str(repo["root"])]) == 1


def test_missing_test_id_reported(repo: dict[str, object]) -> None:
    _write_doc(repo, "notes.md", "Pinned by `test_does_not_exist`.\n")
    findings = _check(repo)
    assert _kinds(findings) == ["test"]
    assert "test_does_not_exist" in findings[0].message
    assert cc.main(["--root", str(repo["root"])]) == 1


def test_allowlisted_hex_passes_and_unallowlisted_fails(repo: dict[str, object]) -> None:
    _write_doc(repo, "notes.md", "Model sha256: `ae5de307…`.\n")
    assert _check(repo) == []
    # The same token with the allowlist entry removed is an error.
    (Path(repo["docs"]) / "citation_allowlist.txt").write_text(
        "[hashes]\n[tests]\n", encoding="utf-8"
    )
    findings = _check(repo)
    assert _kinds(findings) == ["hash"]
    assert "ae5de307" in findings[0].message


def test_review_line_pairing_uses_the_reviewing_pr(repo: dict[str, object]) -> None:
    # The CLOSURE_LEDGER.md:33 pattern: "PR #7 (Nova on Dee's PR #9,
    # <branch>, merge <m7>)" — the merge belongs to the reviewing PR
    # #7, not to the reviewed PR #9 named inside the parens.
    _write_doc(
        repo,
        "notes.md",
        f"Reviews: PR #7 (Nova on Dee's PR #9, `{repo['head']}`, merge `{repo['merge']}`).\n",
    )
    assert _check(repo) == []
    # And the "(PR #N, ..., merge ...)" form, where the PR sits inside
    # the parens it owns.
    _write_doc(
        repo,
        "notes.md",
        f"(PR #7, `{repo['head']}`, merge `{repo['merge']}`).\n",
    )
    assert _check(repo) == []


def test_glob_pattern_is_not_checked(repo: dict[str, object]) -> None:
    _write_doc(repo, "notes.md", "The new Gate B tests (`test_example_*`).\n")
    assert _check(repo) == []


def test_missing_allowlist_fails_closed(repo: dict[str, object]) -> None:
    (Path(repo["docs"]) / "citation_allowlist.txt").unlink()
    assert cc.main(["--root", str(repo["root"])]) == 2


def test_malformed_allowlist_fails_closed(repo: dict[str, object]) -> None:
    (Path(repo["docs"]) / "citation_allowlist.txt").write_text(
        "deadbee\n[hashes]\n", encoding="utf-8"
    )
    assert cc.main(["--root", str(repo["root"])]) == 2


def test_default_scan_covers_top_level_docs(repo: dict[str, object]) -> None:
    # A top-level docs/*.md file is in the default scan (docs/phase4
    # plus top-level docs/*.md), so a bad hash there fails the run.
    top = Path(repo["root"]) / "docs" / "top.md"
    top.write_text("Implemented in commit `deadbee`.\n", encoding="utf-8")
    assert cc.main(["--root", str(repo["root"])]) == 1
    # ... and a good citation there passes.
    top.write_text(f"Implemented in commit `{repo['head']}`.\n", encoding="utf-8")
    assert cc.main(["--root", str(repo["root"])]) == 0


def test_docs_dir_accepts_a_single_file(repo: dict[str, object]) -> None:
    top = Path(repo["root"]) / "docs" / "top.md"
    top.write_text("Implemented in commit `deadbee`.\n", encoding="utf-8")
    assert cc.main(["--root", str(repo["root"]), "--docs-dir", str(top)]) == 1
    assert cc.check_docs([top], Path(repo["root"]), Path(repo["tests"]),
                         cc.load_allowlist(Path(repo["docs"]) / "citation_allowlist.txt")) != []
