"""Check the citations in docs/phase4/*.md and docs/*.md against the repo.

Three checks, all offline (git + the filesystem, no network):

1. Commit hashes. Every 7-40 hex token in the docs must resolve to a
   commit in this repo, unless it is listed in the allowlist file.
   Hex that is not a commit (a sha256 prefix, a DOI fragment, a seed,
   a hash from another repo) goes in the allowlist with a comment
   saying what it is; it is never silently guessed.
2. PR/merge pairs. Every cited "PR #N merge <hash>" pair is checked
   against the merge commit's subject, which GitHub writes as
   "Merge pull request #N from ...". A merge hash cited against the
   wrong PR fails.
3. Test ids. Every cited ``test_*`` name must be a test function
   defined under lab/tests, or a test module (``test_*.py``), unless
   it is listed in the allowlist file.

By default the scan covers ``docs/phase4`` (recursively) plus the
top-level ``docs/*.md`` files (``docs/RULES.md``, ``docs/ROADMAP.md``,
...). It deliberately does NOT cover ``docs/phase1``–``phase3`` or
``phase5``: those hold literature and runner records whose citations
(a long tail of paper IDs and non-test identifiers) have not been
surveyed, and extending the scan there is a separate decision.
``--docs-dir`` (repeatable, each a file or a directory) replaces the
default scan list.

Pairing rule for check 2. A "merge <hash>" mention belongs to the PR
that owns the clause it sits in: if the mention is inside
parentheses, its owner is the "PR #N" that directly precedes the
opening paren (``PR #14 (Claude on Dee's PR #8, ..., merge ...)``
belongs to #14, not to the reviewed PR #8 mentioned inside); if no
PR precedes the paren, the first "PR #N" inside the parens owns it
(``(PR #41, ..., merge ...)`` belongs to #41); otherwise the nearest
preceding "PR #N" on the same line owns it. A merge mention with no
PR anywhere before it on its line is not a pair and is not checked.

Test-id extraction rules for check 3. Names are matched with word
boundaries, so ``test_rows`` inside ``confirmatory_test_run_manifest``
or ``test_specs`` inside ``expected_test_specs`` are not extracted.
A name immediately followed by ``*`` is a glob pattern (``test_g24_*``)
and is not checked.

Usage (from the repo root):

    python -m om_lab.citation_check [--root DIR] [--docs-dir DIR]
        [--tests-dir DIR] [--allowlist FILE]

Exit 0 when every citation checks out, 1 when any finding is
reported, 2 on a usage or environment error (missing docs dir,
missing allowlist file, git unavailable). The allowlist must exist,
even if empty; a missing one fails closed rather than silently
treating every non-commit hex string as an error.

The allowlist file has two sections, ``[hashes]`` and ``[tests]``,
one token per line. ``#`` starts a comment. Every entry needs a
comment saying what the token is and why it is not a repo commit
or a repo test; an uncommented entry is a review smell, not a
checker error, so reviewers should read the file when it changes.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

HEX_RE = re.compile(r"\b[0-9a-f]{7,40}\b")
TEST_RE = re.compile(r"\btest_[A-Za-z0-9_]+\b")
PR_RE = re.compile(r"PR #(\d+)")
MERGE_RE = re.compile(r"merge `?([0-9a-f]{7,40})`?")
TEST_DEF_RE = re.compile(r"^(?:async )?def (test_[A-Za-z0-9_]+)", re.MULTILINE)

DEFAULT_TESTS_DIRNAME = "lab/tests"
ALLOWLIST_FILENAME = "citation_allowlist.txt"


@dataclass(frozen=True)
class Finding:
    """One failed citation: kind, file, line, and what is wrong."""

    kind: str  # "hash" | "pr-merge" | "test"
    path: Path
    line: int
    message: str

    def render(self, base: Path | None = None) -> str:
        rel = self.path
        if base is not None:
            try:
                rel = self.path.relative_to(base)
            except ValueError:
                pass
        return f"{rel}:{self.line}: {self.kind}: {self.message}"


@dataclass(frozen=True)
class Allowlist:
    hashes: frozenset[str]
    tests: frozenset[str]


def load_allowlist(path: Path) -> Allowlist:
    """Parse the allowlist file. Raises ValueError on a malformed file."""
    hashes: set[str] = set()
    tests: set[str] = set()
    section: set[str] | None = None
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            name = line[1:-1].strip()
            if name == "hashes":
                section = hashes
            elif name == "tests":
                section = tests
            else:
                raise ValueError(f"{path}:{lineno}: unknown section {line!r}")
            continue
        if section is None:
            raise ValueError(
                f"{path}:{lineno}: entry {line!r} appears before any "
                "[hashes] or [tests] section"
            )
        section.add(line.split()[0])
    return Allowlist(frozenset(hashes), frozenset(tests))


def git(repo: Path, *args: str, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
    """Run git in repo, returning the completed process (never raises)."""
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        input=input_text,
        capture_output=True,
        text=True,
        check=False,
    )


def resolve_commits(repo: Path, hashes: list[str]) -> dict[str, tuple[bool, str | None]]:
    """Batch-check which hashes are commits. Returns {hash: (is_commit, full_oid)}.

    ``git cat-file --batch-check`` echoes the full object id for a
    found object and the input token for a missing one, in input
    order, so the results are zipped with the inputs.
    """
    result: dict[str, tuple[bool, str | None]] = {}
    if not hashes:
        return result
    proc = git(repo, "cat-file", "--batch-check", input_text="\n".join(hashes) + "\n")
    lines = proc.stdout.splitlines()
    for token, line in zip(hashes, lines):
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "commit":
            result[token] = (True, parts[0])
        else:
            result[token] = (False, None)
    for token in hashes[len(lines):]:
        result[token] = (False, None)
    return result


def merge_subjects(repo: Path, full_oids: list[str]) -> dict[str, str | None]:
    """Map each full merge oid to its subject line (None if unreadable)."""
    subjects: dict[str, str | None] = {oid: None for oid in full_oids}
    if not full_oids:
        return subjects
    proc = git(repo, "log", "--format=%H%x09%s", "--no-walk", *full_oids)
    for line in proc.stdout.splitlines():
        if "\t" not in line:
            continue
        oid, subject = line.split("\t", 1)
        subjects[oid] = subject
    return subjects


def index_tests(tests_dir: Path) -> tuple[set[str], set[str]]:
    """Return (defined test function names, test module stems) under tests_dir."""
    functions: set[str] = set()
    modules: set[str] = set()
    for path in sorted(tests_dir.rglob("test_*.py")):
        modules.add(path.stem)
        functions.update(TEST_DEF_RE.findall(path.read_text(encoding="utf-8")))
    return functions, modules


def owner_pr(line: str, merge_pos: int) -> str | None:
    """Which PR owns a "merge <hash>" mention at merge_pos in line.

    See the module docstring for the rule. Returns the PR number as
    a string, or None when no PR precedes the mention on this line.
    """
    prs = [(m.start(), m.end(), m.group(1)) for m in PR_RE.finditer(line)]
    depth = 0
    open_paren: int | None = None
    for i, ch in enumerate(line[:merge_pos]):
        if ch == "(":
            depth += 1
            open_paren = i
        elif ch == ")":
            depth -= 1
            if depth == 0:
                open_paren = None
    if open_paren is not None:
        for start, end, pr in reversed(prs):
            if end <= open_paren and line[end:open_paren].strip() == "":
                return pr
        inside = [pr for start, _end, pr in prs if open_paren < start < merge_pos]
        if inside:
            return inside[0]
    before = [pr for start, _end, pr in prs if start < merge_pos]
    return before[-1] if before else None


def scan_docs(paths: Path | list[Path]) -> list[Path]:
    """All *.md files under the given files/directories, sorted, deduplicated.

    A directory is scanned recursively; a single *.md file is taken
    as-is. Anything else is ignored.
    """
    if isinstance(paths, Path):
        paths = [paths]
    found: set[Path] = set()
    for path in paths:
        if path.is_file() and path.suffix == ".md":
            found.add(path)
        elif path.is_dir():
            found.update(p for p in path.rglob("*.md") if p.is_file())
    return sorted(found)


def check_docs(
    docs_paths: Path | list[Path], repo: Path, tests_dir: Path, allowlist: Allowlist
) -> list[Finding]:
    """Run all three checks over the docs. Findings are sorted by file, line, kind."""
    findings: list[Finding] = []
    hex_mentions: list[tuple[Path, int, str]] = []
    test_mentions: list[tuple[Path, int, str]] = []
    pair_mentions: list[tuple[Path, int, str, str]] = []
    for path in scan_docs(docs_paths):
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for m in HEX_RE.finditer(line):
                hex_mentions.append((path, lineno, m.group(0)))
            for m in TEST_RE.finditer(line):
                if line[m.end():m.end() + 1] == "*":
                    continue  # glob pattern, e.g. test_g24_*
                test_mentions.append((path, lineno, m.group(0)))
            for m in MERGE_RE.finditer(line):
                pr = owner_pr(line, m.start())
                if pr is not None:
                    pair_mentions.append((path, lineno, pr, m.group(1)))

    # Check 1: every non-allowlisted hex token must resolve to a commit.
    to_resolve = sorted({tok for _p, _l, tok in hex_mentions if tok not in allowlist.hashes})
    resolved = resolve_commits(repo, to_resolve)
    for path, lineno, token in hex_mentions:
        if token in allowlist.hashes:
            continue
        is_commit, _oid = resolved.get(token, (False, None))
        if not is_commit:
            findings.append(
                Finding("hash", path, lineno, f"{token!r} does not resolve to a commit")
            )

    # Check 2: every PR/merge pair must name its PR in the merge subject.
    # Hashes that do not resolve are already reported by check 1.
    merge_hashes = sorted({h for _p, _l, _pr, h in pair_mentions})
    merge_resolved = resolve_commits(repo, merge_hashes)
    full_oids = [oid for h in merge_hashes if (merge_resolved.get(h) or (False, None))[0] for oid in [merge_resolved[h][1]] if oid]
    subjects = merge_subjects(repo, full_oids)
    full_of = {h: merge_resolved[h][1] for h in merge_hashes}
    for path, lineno, pr, token in pair_mentions:
        full = full_of.get(token)
        if full is None:
            continue
        subject = subjects.get(full)
        if subject is None or f"pull request #{pr}" not in subject.lower():
            findings.append(
                Finding(
                    "pr-merge",
                    path,
                    lineno,
                    f"PR #{pr} merge {token} has subject {subject!r}, "
                    f"which does not name PR #{pr}",
                )
            )

    # Check 3: every cited test id must be a test function or module.
    functions, modules = index_tests(tests_dir)
    for path, lineno, token in test_mentions:
        if token in allowlist.tests or token in functions or token in modules:
            continue
        findings.append(
            Finding("test", path, lineno, f"{token!r} is not a test function or test module")
        )

    findings.sort(key=lambda f: (str(f.path), f.line, f.kind, f.message))
    return findings


def find_repo_root(start: Path) -> Path:
    """The git top level containing start, or start itself if not in a repo."""
    proc = subprocess.run(
        ["git", "-C", str(start), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode == 0:
        return Path(proc.stdout.strip())
    return start


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check docs/phase4 citations (commit hashes, PR/merge pairs, test ids) against the repo."
    )
    parser.add_argument("--root", type=Path, default=None,
                        help="repo root (default: git top level of the current directory)")
    parser.add_argument("--docs-dir", type=Path, default=None, action="append",
                        help="file or directory to scan (repeatable; default: <root>/docs/phase4 "
                             "plus the top-level <root>/docs/*.md files)")
    parser.add_argument("--tests-dir", type=Path, default=None,
                        help="test directory to index (default: <root>/lab/tests)")
    parser.add_argument("--allowlist", type=Path, default=None,
                        help="allowlist file (default: <root>/docs/phase4/citation_allowlist.txt)")
    return parser


def default_docs_paths(root: Path) -> list[Path]:
    """The default scan: docs/phase4 (recursive) plus top-level docs/*.md."""
    docs = root / "docs"
    paths: list[Path] = [docs / "phase4"]
    paths.extend(sorted(docs.glob("*.md")))
    return paths


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = args.root if args.root is not None else find_repo_root(Path.cwd())
    docs_paths: list[Path] = args.docs_dir if args.docs_dir is not None else default_docs_paths(root)
    tests_dir = args.tests_dir if args.tests_dir is not None else root / DEFAULT_TESTS_DIRNAME
    allowlist_path = args.allowlist if args.allowlist is not None else root / "docs" / "phase4" / ALLOWLIST_FILENAME
    scanned = scan_docs(docs_paths)
    if not scanned:
        print(f"error: no .md files found under: {', '.join(str(p) for p in docs_paths)}", file=sys.stderr)
        return 2
    if not tests_dir.is_dir():
        print(f"error: tests directory not found: {tests_dir}", file=sys.stderr)
        return 2
    if not allowlist_path.is_file():
        print(
            f"error: allowlist file not found: {allowlist_path} "
            "(create it, even empty, so non-commit hex is allowlisted explicitly)",
            file=sys.stderr,
        )
        return 2
    try:
        allowlist = load_allowlist(allowlist_path)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if git(root, "rev-parse", "--git-dir").returncode != 0:
        print(f"error: not a git repository: {root}", file=sys.stderr)
        return 2
    findings = check_docs(docs_paths, root, tests_dir, allowlist)
    if not findings:
        print(f"OK: {len(scanned)} doc(s), no citation problems")
        return 0
    render_base = root / "docs" if (root / "docs").is_dir() else None
    for finding in findings:
        print(finding.render(render_base))
    n_files = len({f.path for f in findings})
    print(f"{len(findings)} citation problem(s) in {n_files} file(s)", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
