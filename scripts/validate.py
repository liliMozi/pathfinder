#!/usr/bin/env python3
"""Validate Pathfinder's Markdown taxonomy, guide anatomy, and routing docs.

Built from the repository's own rules (README.md and SKILL.md), with the
standard library only:

- SKILL.md map entries match the domains/ tree exactly (classes and subdomains)
- each class has an overview.md fallback and the tree stays two levels deep
- each guide opens with the documented header and carries the four sections
  in order, one bullet per line
- Related lists 1-3 existing targets in <folder>/<name> form, no duplicates
  or self-reference; one-way links are reported, not treated as errors
- subdomain guides outside the README's advisory 350-450 word band are
  warnings; overview.md fallbacks are intentionally shorter by design and
  exempt (they remain in the guide/word totals)
- Named methods accepts both the documented '- **Method**: ...' form and the
  bold imperative form already used by several guides ('- **Check X** ...')
- README.md and README.zh-CN.md map tables link every guide exactly once and
  their count literals match the tree

Requires Python 3.10+ (tested on 3.11 and 3.15; CI pins 3.12).

Exit codes: 0 clean, 1 findings, 2 tool failure.
"""

from __future__ import annotations

import argparse
import re
import sys
import traceback
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

SECTIONS: tuple[str, ...] = (
    "Key ideas",
    "Distinctions experts make",
    "Named methods",
    "Classic traps",
)
HEADER_PREFIXES: tuple[str, ...] = ("Domain:", "Use for:", "Related:")
WORD_BAND_MIN = 350
WORD_BAND_MAX = 450

MAP_BULLET_RE = re.compile(r"^- `([^`]+)/`: (.+)$")
SECTION_HEADING_RE = re.compile(r"^##\s+(.+?)\s*$")
BOLD_BULLET_RE = re.compile(r"^- \*\*.+\*\*: .+$")
BOLD_METHOD_RE = re.compile(r"^- \*\*.+\*\*.+$")
TRAP_BULLET_RE = re.compile(r"^- .+$")
RELATED_TARGET_RE = re.compile(r"^[^/\s]+/[^/\s]+$")
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

README_SPECS: tuple[
    tuple[str, str, tuple[tuple[re.Pattern[str], str, str], ...]], ...
] = (
    (
        "README.md",
        "The Map",
        (
            (re.compile(r"\b(\d+)\s+field\s+guides\b", re.IGNORECASE), "field guides", "guides"),
            (re.compile(r"\b(\d+)\s+subdomains\b", re.IGNORECASE), "subdomains", "subdomains"),
        ),
    ),
    (
        "README.zh-CN.md",
        "知识版图",
        (
            (re.compile(r"(\d+)\s*份领域(?:心智地图|指南)"), "份领域指南", "guides"),
            (re.compile(r"(\d+)\s*个(?:子领域|行业)"), "个子领域", "subdomains"),
        ),
    ),
)


@dataclass(frozen=True)
class Issue:
    path: str
    line: int | None
    message: str


@dataclass
class ValidationResult:
    errors: list[Issue] = field(default_factory=list)
    warnings: list[Issue] = field(default_factory=list)
    classes: int = 0
    subdomains: int = 0
    overviews: int = 0
    total_guides: int = 0
    total_words: int = 0
    skill_words: int = 0
    related_edges: int = 0
    one_way_related: int = 0

    def error(self, path: str, line: int | None, message: str) -> None:
        self.errors.append(Issue(path, line, message))

    def warning(self, path: str, line: int | None, message: str) -> None:
        self.warnings.append(Issue(path, line, message))


@dataclass
class GuideRecord:
    relpath: str
    folder: str
    is_overview: bool
    word_count: int
    domain: str | None
    domain_line: int | None
    related: list[str]
    related_line: int | None
    resolved_related: list[str] = field(default_factory=list)


def _read_text(path: Path, label: str, result: ValidationResult) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        result.error(label, None, f"cannot read file: {exc}")
        return None


def _parse_skill_map(text: str, result: ValidationResult) -> dict[str, list[str]]:
    lines = text.splitlines()
    start: int | None = None
    for index, line in enumerate(lines):
        if line.strip() == "## Map":
            start = index + 1
            break
    if start is None:
        result.error("SKILL.md", None, "missing '## Map' section")
        return {}

    entries: dict[str, list[str]] = {}
    for index in range(start, len(lines)):
        line = lines[index]
        if line.startswith("## "):
            break
        if not line.startswith("- `"):
            continue
        line_number = index + 1
        match = MAP_BULLET_RE.match(line.rstrip())
        if match is None:
            result.error(
                "SKILL.md",
                line_number,
                "malformed map entry; expected '- `<folder>/`: name, ...'",
            )
            continue
        folder = match.group(1).strip()
        raw_names = match.group(2).strip()
        names = [name.strip() for name in raw_names.split(",")] if raw_names else []
        if not names or any(not name for name in names):
            result.error("SKILL.md", line_number, f"map entry for '{folder}' has an empty subdomain name")
            continue
        if folder in entries:
            result.error("SKILL.md", line_number, f"duplicate map entry for class folder '{folder}'")
            continue
        counts = Counter(names)
        for name in sorted(name for name, count in counts.items() if count > 1):
            result.error(
                "SKILL.md",
                line_number,
                f"duplicate subdomain '{name}' in map entry for '{folder}'",
            )
        entries[folder] = names

    if not entries:
        result.error("SKILL.md", None, "'## Map' section lists no classes")
    return entries


def _parse_guide(
    relpath: str,
    folder: str,
    is_overview: bool,
    text: str,
    domains_dir: Path,
    result: ValidationResult,
) -> GuideRecord:
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# ") or not lines[0][2:].strip():
        result.error(relpath, 1 if lines else None, "guide must start with an H1 title ('# <title>')")

    heading_positions: list[int] = []
    heading_names: list[str] = []
    for index, line in enumerate(lines):
        if line.startswith("## "):
            heading_positions.append(index)
            match = SECTION_HEADING_RE.match(line.rstrip())
            heading_names.append(match.group(1) if match else line[3:].strip())

    first_section_index = heading_positions[0] if heading_positions else len(lines)

    domain_value: str | None = None
    domain_line: int | None = None
    related_raw: str | None = None
    related_line: int | None = None

    field_lines: list[tuple[int, str]] = [
        (index + 1, lines[index])
        for index in range(1, first_section_index)
        if lines[index].strip()
    ]
    for position, prefix in enumerate(HEADER_PREFIXES):
        if position >= len(field_lines):
            result.error(relpath, None, f"missing header line '{prefix} <...>' before the first section")
            continue
        line_number, raw_line = field_lines[position]
        stripped = raw_line.strip()
        if not stripped.startswith(prefix):
            snippet = stripped if len(stripped) <= 60 else stripped[:57] + "..."
            result.error(
                relpath,
                line_number,
                f"expected header line starting with '{prefix}'; found '{snippet}'",
            )
            continue
        value = stripped[len(prefix):].strip()
        if not value:
            result.error(relpath, line_number, f"header field '{prefix[:-1]}' is empty")
            continue
        if prefix == "Domain:":
            domain_value = value
            domain_line = line_number
        elif prefix == "Related:":
            related_raw = value
            related_line = line_number

    for line_number, raw_line in field_lines[len(HEADER_PREFIXES):]:
        snippet = raw_line.strip()
        snippet = snippet if len(snippet) <= 60 else snippet[:57] + "..."
        result.error(relpath, line_number, f"unexpected line before the first section: '{snippet}'")

    if heading_names != list(SECTIONS):
        found = ", ".join(f"'{name}'" for name in heading_names) if heading_names else "none"
        result.error(
            relpath,
            heading_positions[0] + 1 if heading_positions else None,
            "sections must be 'Key ideas', 'Distinctions experts make', 'Named methods', "
            f"'Classic traps' in that order; found {found}",
        )
    else:
        for section_index, section_name in enumerate(SECTIONS):
            start = heading_positions[section_index] + 1
            end = (
                heading_positions[section_index + 1]
                if section_index + 1 < len(heading_positions)
                else len(lines)
            )
            entry_count = 0
            for line_index in range(start, end):
                raw_line = lines[line_index].rstrip()
                if not raw_line.strip():
                    continue
                if section_name in ("Key ideas", "Distinctions experts make"):
                    pattern = BOLD_BULLET_RE
                    expected_shape = "- **<term>**: <one line>"
                elif section_name == "Named methods":
                    pattern = BOLD_METHOD_RE
                    expected_shape = "- **<method>** ... (one line)"
                else:
                    pattern = TRAP_BULLET_RE
                    expected_shape = "- <one-line trap>"
                if pattern.match(raw_line) is None:
                    result.error(
                        relpath,
                        line_index + 1,
                        f"{section_name} entry must match '{expected_shape}' on one line",
                    )
                else:
                    entry_count += 1
            if entry_count == 0:
                result.error(
                    relpath,
                    heading_positions[section_index] + 1,
                    f"section '{section_name}' has no entries",
                )

    refs: list[str] = []
    resolved_related: list[str] = []
    if related_raw is not None and related_line is not None:
        raw_refs = [part.strip() for part in related_raw.split(",")]
        if any(not part for part in raw_refs):
            result.error(relpath, related_line, "Related list contains an empty target")
        refs = [part for part in raw_refs if part]
        if not refs:
            result.error(relpath, related_line, "Related must list 1-3 targets")
        else:
            if len(refs) > 3:
                result.error(
                    relpath,
                    related_line,
                    f"Related lists {len(refs)} targets; at most 3 allowed",
                )
            counts = Counter(refs)
            for duplicate in sorted(name for name, count in counts.items() if count > 1):
                result.error(relpath, related_line, f"Related target '{duplicate}' is listed more than once")
            for ref in refs:
                if ref.endswith(".md"):
                    result.error(
                        relpath,
                        related_line,
                        f"Related target '{ref}' must omit the .md extension",
                    )
                elif RELATED_TARGET_RE.match(ref) is None:
                    result.error(
                        relpath,
                        related_line,
                        f"Related target '{ref}' must use the '<folder>/<name>' form",
                    )
                elif ref + ".md" == relpath:
                    result.error(
                        relpath,
                        related_line,
                        f"Related must not reference the guide itself ('{ref}')",
                    )
                elif not (domains_dir / (ref + ".md")).is_file():
                    result.error(
                        relpath,
                        related_line,
                        f"Related target '{ref}.md' does not exist",
                    )
                else:
                    resolved_related.append(ref + ".md")

    return GuideRecord(
        relpath=relpath,
        folder=folder,
        is_overview=is_overview,
        word_count=len(text.split()),
        domain=domain_value,
        domain_line=domain_line,
        related=refs,
        related_line=related_line,
        resolved_related=resolved_related,
    )


def _check_readme(
    root: Path,
    name: str,
    map_heading: str,
    count_specs: tuple[tuple[re.Pattern[str], str, str], ...],
    expected_guides: set[str],
    expected_classes: int,
    expected_total: int,
    expected_subdomains: int,
    result: ValidationResult,
) -> None:
    path = root / name
    if not path.is_file():
        result.error(name, None, "missing required README file")
        return
    text = _read_text(path, name, result)
    if text is None:
        return
    lines = text.splitlines()

    heading = f"## {map_heading}"
    heading_index = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    if heading_index is None:
        result.error(name, None, f"missing '{heading}' section")
    else:
        end = next(
            (j for j in range(heading_index + 1, len(lines)) if lines[j].startswith("## ")),
            len(lines),
        )
        target_counts: Counter[str] = Counter()
        table_rows: list[tuple[int, list[str]]] = []
        for index in range(heading_index + 1, end):
            line = lines[index]
            if not line.lstrip().startswith("|"):
                continue
            links = [m.group(1).strip() for m in MARKDOWN_LINK_RE.finditer(line)]
            domain_links = [
                link.split("#", 1)[0]
                for link in links
                if link.split("#", 1)[0].startswith("domains/")
            ]
            if domain_links:
                table_rows.append((index + 1, domain_links))

        if len(table_rows) != expected_classes:
            result.error(
                name,
                table_rows[0][0] if table_rows else heading_index + 1,
                f"map table has {len(table_rows)} class row(s); expected {expected_classes}",
            )

        for line_number, domain_links in table_rows:
            for target in domain_links:
                relative = target[len("domains/"):].replace("\\", "/")
                target_counts[relative] += 1
                if not (root / target).is_file():
                    result.error(name, line_number, f"map link target '{target}' does not exist")
                if relative not in expected_guides:
                    result.error(name, line_number, f"map link target '{target}' is not a current guide")

        for relative in sorted(rel for rel, count in target_counts.items() if count > 1):
            result.error(
                name,
                None,
                f"map links guide 'domains/{relative}' more than once ({target_counts[relative]} times)",
            )
        for relative in sorted(expected_guides - set(target_counts)):
            result.error(name, None, f"map does not link guide 'domains/{relative}'")

    for regex, label, kind in count_specs:
        matches = list(regex.finditer(text))
        expected = expected_total if kind == "guides" else expected_subdomains
        if not matches:
            result.error(name, None, f"no '{label}' count literal found to verify against the tree")
            continue
        for match in matches:
            value = int(match.group(1))
            line_number = text.count("\n", 0, match.start()) + 1
            if value != expected:
                result.error(
                    name,
                    line_number,
                    f"literal count '{match.group(0).strip()}' does not match the tree "
                    f"({expected} {kind})",
                )


def validate_repo(root: Path) -> ValidationResult:
    """Validate a Pathfinder checkout rooted at root and return all findings."""
    result = ValidationResult()
    domains_dir = root / "domains"

    skill_path = root / "SKILL.md"
    map_entries: dict[str, list[str]] = {}
    skill_present = skill_path.is_file()
    if not skill_present:
        result.error("SKILL.md", None, "missing required SKILL.md file")
    else:
        skill_text = _read_text(skill_path, "SKILL.md", result)
        if skill_text is not None:
            result.skill_words = len(skill_text.split())
            map_entries = _parse_skill_map(skill_text, result)

    if not domains_dir.is_dir():
        result.error("domains", None, "missing required domains/ directory")
        return result

    records: list[GuideRecord] = []
    actual_map: dict[str, list[str]] = {}
    by_folder: dict[str, list[GuideRecord]] = defaultdict(list)

    class_dirs = sorted(
        (entry for entry in domains_dir.iterdir() if entry.is_dir()),
        key=lambda entry: entry.name,
    )
    for entry in sorted(domains_dir.iterdir(), key=lambda item: item.name):
        if not entry.is_dir():
            result.error("domains", None, f"unexpected file at domains root: '{entry.name}'")

    result.classes = len(class_dirs)
    for class_dir in class_dirs:
        folder = class_dir.name
        for child in sorted(class_dir.iterdir(), key=lambda item: item.name):
            if child.is_dir():
                result.error(
                    f"domains/{folder}",
                    None,
                    f"nested directory '{child.name}' is not allowed (keep the tree to two levels)",
                )

        guide_paths = sorted(
            (
                child
                for child in class_dir.iterdir()
                if child.is_file() and child.suffix == ".md"
            ),
            key=lambda item: item.name,
        )
        if not guide_paths:
            result.error(f"domains/{folder}", None, "class folder contains no Markdown guides")
            actual_map[folder] = []
            continue
        names = {guide_path.name for guide_path in guide_paths}
        if "overview.md" not in names:
            result.error(
                f"domains/{folder}/overview.md",
                None,
                "class folder is missing its overview.md fallback",
            )

        subdomain_names: list[str] = []
        for guide_path in guide_paths:
            is_overview = guide_path.name == "overview.md"
            if not is_overview:
                subdomain_names.append(guide_path.stem)
            relpath = guide_path.relative_to(domains_dir).as_posix()
            text = _read_text(guide_path, relpath, result)
            if text is None:
                continue
            record = _parse_guide(
                relpath=relpath,
                folder=folder,
                is_overview=is_overview,
                text=text,
                domains_dir=domains_dir,
                result=result,
            )
            records.append(record)
            by_folder[folder].append(record)
            result.total_words += record.word_count
            if is_overview:
                result.overviews += 1
        actual_map[folder] = sorted(subdomain_names)
        result.subdomains += len(subdomain_names)

    result.total_guides = len(records)

    if skill_present:
        for folder in sorted(set(map_entries) | set(actual_map)):
            in_map = folder in map_entries
            in_tree = folder in actual_map
            if in_tree and not in_map:
                result.error(
                    "SKILL.md",
                    None,
                    f"class folder 'domains/{folder}' is missing from the map",
                )
            elif in_map and not in_tree:
                result.error(
                    "SKILL.md",
                    None,
                    f"map lists class folder '{folder}' with no domains/{folder} directory",
                )
            else:
                map_names = set(map_entries[folder])
                tree_names = set(actual_map[folder])
                for name in sorted(map_names - tree_names):
                    result.error(
                        "SKILL.md",
                        None,
                        f"map lists unknown subdomain '{folder}/{name}'",
                    )
                for name in sorted(tree_names - map_names):
                    result.error(
                        "SKILL.md",
                        None,
                        f"subdomain '{folder}/{name}' is not listed in the SKILL.md map",
                    )

    for folder, folder_records in sorted(by_folder.items()):
        reference = next(
            (record for record in folder_records if record.is_overview and record.domain),
            None,
        ) or next((record for record in folder_records if record.domain), None)
        if reference is None or not reference.domain:
            continue
        for record in folder_records:
            if record.domain and record.domain != reference.domain:
                result.error(
                    record.relpath,
                    record.domain_line,
                    f"Domain header '{record.domain}' does not match '{reference.relpath}' "
                    f"('{reference.domain}')",
                )

    for record in records:
        if record.is_overview:
            continue
        if not (WORD_BAND_MIN <= record.word_count <= WORD_BAND_MAX):
            result.warning(
                record.relpath,
                None,
                f"word count {record.word_count} is outside the advisory "
                f"{WORD_BAND_MIN}-{WORD_BAND_MAX} band",
            )

    edge_set = {
        (record.relpath, target)
        for record in records
        for target in record.resolved_related
    }
    result.related_edges = len(edge_set)
    result.one_way_related = sum(1 for a, b in edge_set if (b, a) not in edge_set)

    expected_guides = {record.relpath for record in records}
    for name, map_heading, count_specs in README_SPECS:
        _check_readme(
            root=root,
            name=name,
            map_heading=map_heading,
            count_specs=count_specs,
            expected_guides=expected_guides,
            expected_classes=result.classes,
            expected_total=result.total_guides,
            expected_subdomains=result.subdomains,
            result=result,
        )

    return result


def _format_issue(issue: Issue, level: str) -> str:
    location = f"{issue.path}:{issue.line}" if issue.line is not None else issue.path
    return f"{level} {location}: {issue.message}"


def format_report(result: ValidationResult, strict_words: bool = False) -> str:
    lines = [
        "pathfinder validation: "
        f"{result.classes} class(es), {result.subdomains} subdomain(s), "
        f"{result.overviews} overview(s), {result.total_guides} guide(s), "
        f"{result.total_words} total word(s), SKILL.md {result.skill_words} word(s)",
    ]
    for issue in sorted(result.errors, key=lambda item: (item.path, item.line or 0, item.message)):
        lines.append(_format_issue(issue, "ERROR"))
    for issue in sorted(result.warnings, key=lambda item: (item.path, item.line or 0, item.message)):
        lines.append(_format_issue(issue, "WARN "))
    lines.append(
        f"Related graph: {result.related_edges} edge(s), "
        f"{result.one_way_related} one-way link(s) (report only)"
    )
    suffix = " (strict-words: warnings fail)" if strict_words else ""
    lines.append(
        f"Summary: {len(result.errors)} error(s), {len(result.warnings)} warning(s){suffix}"
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate Pathfinder's guides, routing map, and README links.",
        epilog=(
            "Design exceptions: word-band warnings apply to subdomain guides only "
            "(overview.md fallbacks are shorter by design and exempt); Named methods "
            "accepts both '- **Method**: ...' and bold imperative entries (for example "
            "'- **Check X** ...'). Requires Python 3.10+ (tested on 3.11 and 3.15; "
            "CI uses 3.12)."
        ),
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Pathfinder repository root (default: parent of scripts/)",
    )
    parser.add_argument(
        "--strict-words",
        action="store_true",
        help="Return exit 1 when advisory word-count warnings are present",
    )
    args = parser.parse_args(argv)
    if sys.version_info < (3, 10):
        print("validator error: Python 3.10 or newer is required", file=sys.stderr)
        return 2
    root = args.root
    if not root.is_dir():
        print(f"validator error: repository root not found: {root}", file=sys.stderr)
        return 2
    try:
        result = validate_repo(root.resolve())
    except Exception:
        traceback.print_exc()
        print("validator error: unexpected failure while validating repository", file=sys.stderr)
        return 2
    print(format_report(result, args.strict_words))
    if result.errors or (args.strict_words and result.warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
