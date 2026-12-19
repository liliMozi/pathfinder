"""Tests for scripts/validate.py using temporary fixture repositories."""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import validate  # noqa: E402


def guide_text(
    title: str,
    domain: str,
    use_for: str,
    related: list[str],
    words: int | None = None,
) -> str:
    """Build a minimal valid guide; optionally pad Key ideas to a target word count."""
    lines = [
        f"# {title}",
        f"Domain: {domain}",
        f"Use for: {use_for}",
        "Related: " + ", ".join(related),
        "",
        "## Key ideas",
        "- **Base idea**: a short definition.",
        "",
        "## Distinctions experts make",
        "- **A vs B**: a short distinction.",
        "",
        "## Named methods",
        "- **Method**: a short method.",
        "",
        "## Classic traps",
        "- A short trap.",
        "",
    ]
    if words is not None:
        base_count = len("\n".join(lines).split())
        needed = words - base_count - 2
        if needed <= 0:
            raise AssertionError(f"fixture base text already exceeds {words} words")
        insert_at = lines.index("- **Base idea**: a short definition.") + 1
        lines.insert(insert_at, "- **Padding**: " + " ".join(["detail"] * needed))
    return "\n".join(lines) + "\n"


def make_repo(parent: Path) -> Path:
    """Create a tiny valid Pathfinder-style checkout under parent."""
    root = parent / "pathfinder"
    folder = root / "domains" / "000-computing-information"
    folder.mkdir(parents=True)

    (folder / "overview.md").write_text(
        guide_text(
            "Computing and information: overview",
            "Computing and information",
            "general computing questions.",
            ["000-computing-information/alpha-guide"],
        ),
        encoding="utf-8",
    )
    guides = [
        (
            "alpha-guide",
            "Alpha guide",
            "alpha questions.",
            ["000-computing-information/overview"],
        ),
        (
            "beta-guide",
            "Beta guide",
            "beta questions.",
            ["000-computing-information/alpha-guide"],
        ),
    ]
    for stem, title, use_for, related in guides:
        (folder / f"{stem}.md").write_text(
            guide_text(
                title,
                "Computing and information",
                use_for,
                related,
                words=400,
            ),
            encoding="utf-8",
        )

    (root / "SKILL.md").write_text(
        "# Pathfinder\n\n## Map\n\n"
        "- `000-computing-information/`: alpha-guide, beta-guide\n",
        encoding="utf-8",
    )
    (root / "README.md").write_text(
        "# Pathfinder fixture\n\n"
        "This fixture contains 3 field guides across 2 subdomains.\n\n"
        "## The Map\n\n"
        "| Class | Domain & Overview | Subdomains |\n"
        "| :--- | :--- | :--- |\n"
        "| **`000`** | **Computing & Information**<br>"
        "[`overview`](domains/000-computing-information/overview.md) | "
        "[`alpha-guide`](domains/000-computing-information/alpha-guide.md) · "
        "[`beta-guide`](domains/000-computing-information/beta-guide.md) |\n",
        encoding="utf-8",
    )
    (root / "README.zh-CN.md").write_text(
        "# Pathfinder 测试夹具\n\n"
        "本仓库含 3 份领域指南与 2 个子领域。\n\n"
        "## 知识版图\n\n"
        "| 分类号 | 主类与兜底总览 | 子领域指南 |\n"
        "| :--- | :--- | :--- |\n"
        "| **`000`** | **计算与信息**<br>"
        "[`overview`](domains/000-computing-information/overview.md) | "
        "[`alpha-guide`](domains/000-computing-information/alpha-guide.md) · "
        "[`beta-guide`](domains/000-computing-information/beta-guide.md) |\n",
        encoding="utf-8",
    )
    return root


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise AssertionError(f"{old!r} not found in {path}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def run_main(root: Path, *args: str) -> tuple[int, str, str]:
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = validate.main(["--root", str(root), *args])
    return code, stdout.getvalue(), stderr.getvalue()


class ValidateFixtureTests(unittest.TestCase):
    def assert_fixture_error(self, mutate, fragment: str) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(Path(tmp))
            mutate(root)
            result = validate.validate_repo(root)
            messages = [issue.message for issue in result.errors]
            self.assertTrue(
                any(fragment in message for message in messages),
                f"expected {fragment!r} in error messages, got {messages!r}",
            )

    def test_clean_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(Path(tmp))
            result = validate.validate_repo(root)
            self.assertEqual(result.errors, [])
            self.assertEqual(result.warnings, [])
            self.assertEqual(result.classes, 1)
            self.assertEqual(result.subdomains, 2)
            self.assertEqual(result.overviews, 1)
            self.assertEqual(result.total_guides, 3)
            self.assertEqual(result.total_guides, result.subdomains + result.overviews)
            code, stdout, _ = run_main(root)
            self.assertEqual(code, 0)
            self.assertIn("Summary: 0 error(s), 0 warning(s)", stdout)

    def test_map_tree_mismatches(self) -> None:
        with self.subTest(case="missing-from-map"):
            self.assert_fixture_error(
                lambda root: edit(
                    root / "SKILL.md",
                    "alpha-guide, beta-guide",
                    "alpha-guide",
                ),
                "not listed in the SKILL.md map",
            )
        with self.subTest(case="unknown-in-map"):
            self.assert_fixture_error(
                lambda root: edit(
                    root / "SKILL.md",
                    "alpha-guide, beta-guide",
                    "alpha-guide, beta-guide, gamma-guide",
                ),
                "unknown subdomain",
            )
        with self.subTest(case="missing-overview"):
            self.assert_fixture_error(
                lambda root: (
                    root / "domains" / "000-computing-information" / "overview.md"
                ).unlink(),
                "missing its overview.md fallback",
            )
        with self.subTest(case="nested-directory"):
            self.assert_fixture_error(
                lambda root: (
                    root / "domains" / "000-computing-information" / "nested"
                ).mkdir(),
                "nested directory",
            )

    def test_heading_and_bullet_shape(self) -> None:
        with self.subTest(case="sections"):
            self.assert_fixture_error(
                lambda root: edit(
                    root / "domains" / "000-computing-information" / "alpha-guide.md",
                    "## Named methods",
                    "## Methods",
                ),
                "sections must be",
            )
        with self.subTest(case="bullet"):
            self.assert_fixture_error(
                lambda root: edit(
                    root / "domains" / "000-computing-information" / "alpha-guide.md",
                    "- **Base idea**: a short definition.",
                    "Base idea paragraph.",
                ),
                "Key ideas entry must match",
            )

    def test_related_rules(self) -> None:
        cases = [
            (
                "too-many",
                "Related: 000-computing-information/overview, "
                "000-computing-information/beta-guide, "
                "000-computing-information/overview, "
                "000-computing-information/beta-guide",
                "at most 3 allowed",
            ),
            (
                "duplicate",
                "Related: 000-computing-information/overview, "
                "000-computing-information/overview",
                "listed more than once",
            ),
            (
                "md-suffix",
                "Related: 000-computing-information/overview.md",
                "must omit the .md extension",
            ),
            (
                "malformed",
                "Related: overview",
                "'<folder>/<name>' form",
            ),
            (
                "unresolved",
                "Related: 000-computing-information/missing-guide",
                "does not exist",
            ),
            (
                "self-reference",
                "Related: 000-computing-information/alpha-guide",
                "must not reference the guide itself",
            ),
        ]
        alpha = Path("domains") / "000-computing-information" / "alpha-guide.md"
        for name, replacement, fragment in cases:
            with self.subTest(case=name):
                self.assert_fixture_error(
                    lambda root, rel=alpha, text=replacement: edit(
                        root / rel,
                        "Related: 000-computing-information/overview",
                        text,
                    ),
                    fragment,
                )

    def test_word_count_warning_is_advisory_and_strict_words_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(Path(tmp))
            alpha = root / "domains" / "000-computing-information" / "alpha-guide.md"
            alpha.write_text(
                guide_text(
                    "Alpha guide",
                    "Computing and information",
                    "alpha questions.",
                    ["000-computing-information/overview"],
                    words=300,
                ),
                encoding="utf-8",
            )
            result = validate.validate_repo(root)
            self.assertEqual(result.errors, [])
            self.assertEqual(len(result.warnings), 1)
            self.assertIn("outside the advisory", result.warnings[0].message)

            code, stdout, _ = run_main(root)
            self.assertEqual(code, 0)
            self.assertIn("WARN", stdout)
            self.assertIn("Summary: 0 error(s), 1 warning(s)", stdout)

            self.assertIn("000-computing-information/alpha-guide.md", stdout)

            strict_code, strict_stdout, _ = run_main(root, "--strict-words")
            self.assertEqual(strict_code, 1)
            self.assertIn("000-computing-information/alpha-guide.md", strict_stdout)
            self.assertIn("strict-words: warnings fail", strict_stdout)

    def test_overview_exempt_from_word_band_and_named_methods_forms(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(Path(tmp))
            overview = root / "domains" / "000-computing-information" / "overview.md"
            beta = root / "domains" / "000-computing-information" / "beta-guide.md"

            overview_words = len(overview.read_text(encoding="utf-8").split())
            self.assertLess(overview_words, validate.WORD_BAND_MIN)

            beta_text = beta.read_text(encoding="utf-8")
            self.assertIn("- **Method**: a short method.", beta_text)
            edit(
                beta,
                "- **Method**: a short method.",
                "- **Method**: a short method.\n"
                "- **Check the constraint** before changing the layout.",
            )

            result = validate.validate_repo(root)
            self.assertEqual(result.errors, [])
            self.assertEqual(result.warnings, [])

    def test_readme_map_links(self) -> None:
        with self.subTest(case="broken-link"):
            self.assert_fixture_error(
                lambda root: edit(
                    root / "README.md",
                    "domains/000-computing-information/beta-guide.md",
                    "domains/000-computing-information/missing.md",
                ),
                "does not exist",
            )
        with self.subTest(case="missing-link"):
            self.assert_fixture_error(
                lambda root: edit(
                    root / "README.zh-CN.md",
                    "[`beta-guide`](domains/000-computing-information/beta-guide.md)",
                    "`beta-guide`",
                ),
                "map does not link guide",
            )

    def test_readme_count_literals(self) -> None:
        with self.subTest(case="english"):
            self.assert_fixture_error(
                lambda root: edit(root / "README.md", "3 field guides", "4 field guides"),
                "does not match the tree",
            )
        with self.subTest(case="chinese"):
            self.assert_fixture_error(
                lambda root: edit(root / "README.zh-CN.md", "2 个子领域", "5 个子领域"),
                "does not match the tree",
            )

    def test_determinism_and_exit_codes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(Path(tmp))
            first_code, first_stdout, _ = run_main(root)
            second_code, second_stdout, _ = run_main(root)
            self.assertEqual(first_code, 0)
            self.assertEqual(second_code, 0)
            self.assertEqual(first_stdout, second_stdout)

        with tempfile.TemporaryDirectory() as tmp:
            missing_root = Path(tmp) / "does-not-exist"
            code, _, stderr = run_main(missing_root)
            self.assertEqual(code, 2)
            self.assertIn("repository root not found", stderr)

        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(Path(tmp))
            edit(root / "SKILL.md", "alpha-guide, beta-guide", "alpha-guide")
            code, stdout, _ = run_main(root)
            self.assertEqual(code, 1)
            self.assertIn("Summary: 1 error(s)", stdout)


if __name__ == "__main__":
    unittest.main()
