#!/usr/bin/env python3
"""
verify-far-versions.py

Reads all .md files in knowledge/ and checks the far_version field against
CURRENT_FAC. Flags notes that have not been verified against the current
Federal Acquisition Circular.

MAINTENANCE: Update CURRENT_FAC after each new FAC is published.
FAC numbering format: FAC-YYYY-NN (e.g., FAC-2025-06)

Federal Register URL for FAC tracking:
https://www.federalregister.gov/agencies/federal-acquisition-regulatory-council

Usage:
    python scripts/verify-far-versions.py
    python scripts/verify-far-versions.py --knowledge-dir path/to/knowledge
    python scripts/verify-far-versions.py --strict   # exit code 1 if any stale
"""
import argparse
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML required. Install with: pip install pyyaml")
    sys.exit(1)

# ─────────────────────────────────────────────────────────────────────────────
# UPDATE THIS AFTER EACH NEW FEDERAL ACQUISITION CIRCULAR
# ─────────────────────────────────────────────────────────────────────────────
CURRENT_FAC = "FAC-2025-06"
# FAC-2025-06: effective October 1, 2025 — raised SAT to $350K, MPT to $15K
# ─────────────────────────────────────────────────────────────────────────────


def parse_frontmatter(content: str) -> dict:
    """Extract YAML frontmatter from a markdown file."""
    if not content.startswith("---"):
        return {}
    parts = content.split("---", 2)
    if len(parts) < 3:
        return {}
    try:
        return yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError:
        return {}


def fac_to_tuple(fac: str) -> tuple:
    """Convert 'FAC-YYYY-NN' to (YYYY, NN) for comparison.
    Returns (0, 0) for any unrecognized format."""
    try:
        parts = fac.split("-")
        if len(parts) == 3 and parts[0] == "FAC":
            return (int(parts[1]), int(parts[2]))
    except (ValueError, AttributeError):
        pass
    return (0, 0)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check FAR version currency of knowledge notes."
    )
    parser.add_argument(
        "--knowledge-dir",
        default="knowledge",
        help="Path to the knowledge directory (default: knowledge/)"
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 1 if any notes are stale or missing far_version"
    )
    args = parser.parse_args()

    knowledge_dir = Path(args.knowledge_dir)
    if not knowledge_dir.exists():
        print(f"ERROR: Knowledge directory not found: {knowledge_dir}")
        return 1

    current_tuple = fac_to_tuple(CURRENT_FAC)
    stale: list[tuple[Path, str]] = []
    missing: list[Path] = []
    current: list[Path] = []
    skipped: list[Path] = []

    for md_file in sorted(knowledge_dir.rglob("*.md")):
        if md_file.name == "_index.md":
            skipped.append(md_file)
            continue
        content = md_file.read_text(encoding="utf-8")
        fm = parse_frontmatter(content)

        note_fac = fm.get("far_version")
        if not note_fac:
            missing.append(md_file)
        elif fac_to_tuple(str(note_fac)) < current_tuple:
            stale.append((md_file, str(note_fac)))
        else:
            current.append(md_file)

    # ── Report ────────────────────────────────────────────────────────────────
    print(f"FAR Version Currency Report")
    print(f"Current FAC: {CURRENT_FAC}")
    print("=" * 56)
    print(f"  Current   : {len(current):3d} notes")
    print(f"  Stale     : {len(stale):3d} notes")
    print(f"  Missing   : {len(missing):3d} notes")
    print(f"  Skipped   : {len(skipped):3d} files (_index.md excluded)")
    print()

    if stale:
        print("STALE — need review against current FAC:")
        for path, version in stale:
            rel = path.relative_to(knowledge_dir.parent)
            print(f"  {rel}  (last verified: {version})")
        print()

    if missing:
        print("MISSING far_version field:")
        for path in missing:
            rel = path.relative_to(knowledge_dir.parent)
            print(f"  {rel}")
        print()

    if not stale and not missing:
        print("All notes are current. No action needed.")

    if args.strict and (stale or missing):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
