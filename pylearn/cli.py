"""Learner-facing command line interface."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pylearn.project import (
    find_project_root,
    iter_lessons,
    lesson_path,
    load_yaml,
    normalize_lesson_id,
)
from pylearn.runner.pytest_runner import run_lesson_pytest


def main(argv: list[str] | None = None) -> int:
    """Run the pylearn CLI."""
    parser = argparse.ArgumentParser(prog="pylearn")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List lessons in curriculum order.")

    test_parser = subparsers.add_parser("test", help="Run pytest for one lesson.")
    test_parser.add_argument("lesson")

    hint_parser = subparsers.add_parser("hint", help="Show lesson hints.")
    hint_parser.add_argument("lesson")
    hint_parser.add_argument("--level", type=int, default=1)

    args = parser.parse_args(argv)
    root = find_project_root()

    try:
        if args.command == "list":
            return _list(root)
        if args.command == "test":
            return _test(root, args.lesson)
        if args.command == "hint":
            return _hint(root, args.lesson, args.level)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 2


def _list(root: Path) -> int:
    current_track = ""
    for lesson in iter_lessons(root):
        if lesson.track_id != current_track:
            current_track = lesson.track_id
            print(current_track)
        print(f"  {lesson.lesson_id}  {lesson.title}")
    return 0


def _test(root: Path, raw_lesson: str) -> int:
    canonical = normalize_lesson_id(root, raw_lesson)
    outcome = run_lesson_pytest(root, lesson_path(root, canonical))
    if outcome.stdout:
        print(outcome.stdout, end="")
    if outcome.stderr:
        print(outcome.stderr, end="", file=sys.stderr)

    if outcome.passed:
        print(f"PASS: {canonical}")
        print("All learner-facing tests passed.")
        return 0
    if outcome.import_or_collection_error:
        print(f"IMPORT ERROR: {canonical}")
        print(
            "The lesson could not be imported or collected. Review the traceback above."
        )
        return 1

    first = outcome.failing_nodes[0] if outcome.failing_nodes else "unknown"
    print(f"FAIL: {canonical}")
    print(f"First failing test: {first}")
    print(f"Failing tests: {outcome.failure_count}")
    return 1


def _hint(root: Path, raw_lesson: str, level: int) -> int:
    if level < 1:
        raise ValueError("--level must be a positive integer.")
    canonical = normalize_lesson_id(root, raw_lesson)
    data = load_yaml(lesson_path(root, canonical) / "hints.yaml")
    hints = sorted(data["hints"], key=lambda item: item["level"])
    shown = [hint for hint in hints if hint["level"] <= level]
    if not shown:
        raise ValueError(f"No hints are available up to level {level}.")
    for hint in shown:
        print(f"{hint['level']}. {hint['text']}")
    return 0
