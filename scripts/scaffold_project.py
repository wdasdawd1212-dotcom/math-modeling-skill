#!/usr/bin/env python3
"""Create a reproducible mathematical-modeling project from the bundled template."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


TEXT_SUFFIXES = {".md", ".py", ".toml", ".json", ".txt", ".gitignore"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Directory to create")
    parser.add_argument("--title", default="Mathematical Modeling Project")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Merge into a non-empty directory and overwrite template-owned files",
    )
    return parser.parse_args()


def is_filesystem_root(path: Path) -> bool:
    return path == Path(path.anchor)


def replace_tokens(root: Path, title: str) -> None:
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if path.name != ".gitignore" and path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        content = path.read_text(encoding="utf-8")
        updated = content.replace("{{PROJECT_TITLE}}", title)
        if updated != content:
            path.write_text(updated, encoding="utf-8", newline="\n")


def main() -> int:
    args = parse_args()
    template = (Path(__file__).resolve().parent.parent / "assets" / "project-template").resolve()
    output = args.output.expanduser().resolve()

    if not template.is_dir():
        print(f"ERROR: bundled template not found: {template}", file=sys.stderr)
        return 2
    if is_filesystem_root(output):
        print("ERROR: refusing to scaffold into a filesystem root", file=sys.stderr)
        return 2
    if output == template or template in output.parents:
        print("ERROR: output cannot be the bundled template directory", file=sys.stderr)
        return 2

    nonempty = output.exists() and any(output.iterdir())
    if nonempty and not args.force:
        print(
            f"ERROR: destination is not empty: {output}\n"
            "Choose an empty path or pass --force only after confirming overwrites.",
            file=sys.stderr,
        )
        return 2

    shutil.copytree(template, output, dirs_exist_ok=args.force)
    replace_tokens(output, args.title)
    print(f"Created modeling project: {output}")
    print("Next: complete problem.md, place source data in data/raw, and run the data profiler.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
