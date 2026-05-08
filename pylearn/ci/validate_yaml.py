"""Curriculum integrity validation for the Python Learning Program MVP."""

from __future__ import annotations

import argparse
import ast
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from pylearn.project import iter_lessons, load_yaml
from pylearn.runner.pytest_runner import run_lesson_pytest

ALLOWED_DIFFICULTIES = {"beginner", "intermediate"}
ALLOWED_UNSOLVED_STATES = {"test-fail", "import-fail"}
ALLOWED_HINT_CATEGORIES = {"concept", "implementation", "debugging", "testing"}


def main(argv: list[str] | None = None) -> int:
    """Run curriculum integrity checks."""
    parser = argparse.ArgumentParser(prog="pylearn-ci")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument(
        "--skip-ruff", action="store_true", help="Skip repository-wide ruff checks."
    )
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    errors = validate_project(root)
    if not args.skip_ruff:
        errors.extend(run_ruff_checks(root))

    if errors:
        for error in errors:
            print(error)
        return 1
    print("Curriculum integrity checks passed.")
    return 0


def validate_project(root: Path) -> list[str]:
    """Validate metadata, lesson states, solutions, and root collection."""
    errors: list[str] = []
    curriculum = _load_mapping(root / "curriculum.yaml", errors)
    if curriculum is None:
        return errors

    lesson_refs: set[tuple[str, str]] = set()
    errors.extend(_validate_curriculum(root, curriculum, lesson_refs))
    for track_id, lesson_id in sorted(lesson_refs):
        errors.extend(_validate_lesson(root, track_id, lesson_id))
    errors.extend(_validate_no_unlisted_lessons(root, lesson_refs))
    errors.extend(_validate_root_collects_no_solutions(root))

    if not errors:
        for lesson in iter_lessons(root):
            lesson_dir = root / "lessons" / lesson.track_id / lesson.lesson_id
            metadata = load_yaml(lesson_dir / "lesson.yaml")
            outcome = run_lesson_pytest(root, lesson_dir)
            errors.extend(_validate_unsolved_state(lesson_dir, metadata, outcome))
        errors.extend(_validate_solved_state(root))
    return errors


def run_ruff_checks(root: Path) -> list[str]:
    """Run repository-wide ruff format and lint checks."""
    errors: list[str] = []
    for command in (
        [sys.executable, "-m", "ruff", "format", "--check", "."],
        [sys.executable, "-m", "ruff", "check", "."],
    ):
        completed = subprocess.run(
            command, cwd=root, text=True, capture_output=True, check=False
        )
        if completed.returncode != 0:
            errors.append(
                f"{' '.join(command)} failed:\n{completed.stdout}{completed.stderr}"
            )
    return errors


def _load_mapping(path: Path, errors: list[str]) -> dict[str, Any] | None:
    if not path.is_file():
        errors.append(f"{path}: file is required")
        return None
    try:
        data = load_yaml(path)
    except Exception as exc:  # noqa: BLE001 - CLI validation reports parser details.
        errors.append(f"{path}: YAML parse error: {exc}")
        return None
    if not isinstance(data, dict):
        errors.append(f"{path}: expected mapping")
        return None
    return data


def _reject_unknown(path: Path, data: dict[str, Any], allowed: set[str]) -> list[str]:
    return [f"{path}: unknown field '{key}'" for key in sorted(set(data) - allowed)]


def _validate_curriculum(
    root: Path, data: dict[str, Any], lesson_refs: set[tuple[str, str]]
) -> list[str]:
    path = root / "curriculum.yaml"
    errors = _reject_unknown(path, data, {"version", "tracks"})
    if data.get("version") != 1:
        errors.append(f"{path}: field 'version' expected integer value 1")
    tracks = data.get("tracks")
    if not isinstance(tracks, list) or not tracks:
        errors.append(f"{path}: field 'tracks' expected non-empty list")
        return errors

    seen_tracks: set[str] = set()
    for index, track in enumerate(tracks):
        if not isinstance(track, dict):
            errors.append(f"{path}: field 'tracks[{index}]' expected mapping")
            continue
        errors.extend(
            _reject_unknown(path, track, {"id", "title", "difficulty", "lessons"})
        )
        track_id = track.get("id")
        if not isinstance(track_id, str) or not track_id:
            errors.append(
                f"{path}: field 'tracks[{index}].id' expected non-empty string"
            )
            continue
        if track_id in seen_tracks:
            errors.append(
                f"{path}: field 'tracks[{index}].id' duplicate track id '{track_id}'"
            )
        seen_tracks.add(track_id)
        if not (root / "lessons" / track_id).is_dir():
            errors.append(
                f"{path}: field 'tracks[{index}].id' missing lessons/{track_id}/ directory"
            )
        if not isinstance(track.get("title"), str) or not track["title"]:
            errors.append(
                f"{path}: field 'tracks[{index}].title' expected non-empty string"
            )
        if track.get("difficulty") not in ALLOWED_DIFFICULTIES:
            errors.append(
                f"{path}: field 'tracks[{index}].difficulty' expected beginner or intermediate"
            )
        lessons = track.get("lessons")
        if not isinstance(lessons, list) or not lessons:
            errors.append(
                f"{path}: field 'tracks[{index}].lessons' expected non-empty list"
            )
            continue
        seen_lessons: set[str] = set()
        for lesson_index, lesson_id in enumerate(lessons):
            if not isinstance(lesson_id, str) or not lesson_id:
                errors.append(
                    f"{path}: field 'tracks[{index}].lessons[{lesson_index}]' expected non-empty string"
                )
                continue
            if lesson_id in seen_lessons:
                errors.append(
                    f"{path}: field 'tracks[{index}].lessons[{lesson_index}]' duplicate lesson '{lesson_id}'"
                )
            seen_lessons.add(lesson_id)
            lesson_refs.add((track_id, lesson_id))
            if not (root / "lessons" / track_id / lesson_id).is_dir():
                errors.append(
                    f"{path}: field 'tracks[{index}].lessons[{lesson_index}]' missing lesson directory"
                )
    return errors


def _validate_lesson(root: Path, track_id: str, lesson_id: str) -> list[str]:
    lesson_dir = root / "lessons" / track_id / lesson_id
    errors: list[str] = []
    for name in ("lesson.py", "test_lesson.py", "lesson.yaml", "hints.yaml"):
        if not (lesson_dir / name).is_file():
            errors.append(f"{lesson_dir / name}: file is required")
    solution_dir = root / "solutions" / track_id / lesson_id
    solution_file = solution_dir / "lesson.py"
    if not solution_file.is_file():
        errors.append(f"{solution_file}: file is required")
    extra_solution_files = [
        path for path in solution_dir.glob("*.py") if path.name != "lesson.py"
    ]
    for path in extra_solution_files:
        errors.append(f"{path}: MVP solution directory may contain only lesson.py")
    if errors:
        return errors

    lesson_data = _load_mapping(lesson_dir / "lesson.yaml", errors)
    hints_data = _load_mapping(lesson_dir / "hints.yaml", errors)
    if lesson_data is not None:
        errors.extend(
            _validate_lesson_yaml(
                lesson_dir / "lesson.yaml", lesson_data, lesson_dir / "test_lesson.py"
            )
        )
    if hints_data is not None:
        errors.extend(_validate_hints_yaml(lesson_dir / "hints.yaml", hints_data))
    return errors


def _validate_lesson_yaml(
    path: Path, data: dict[str, Any], test_path: Path
) -> list[str]:
    errors = _reject_unknown(
        path,
        data,
        {"title", "unsolved_state", "concepts", "difficulty", "infrastructure_tests"},
    )
    if not isinstance(data.get("title"), str) or not data["title"]:
        errors.append(f"{path}: field 'title' expected non-empty string")
    if data.get("unsolved_state") not in ALLOWED_UNSOLVED_STATES:
        errors.append(
            f"{path}: field 'unsolved_state' expected test-fail or import-fail"
        )
    concepts = data.get("concepts")
    if not isinstance(concepts, list) or not concepts:
        errors.append(f"{path}: field 'concepts' expected non-empty list")
    elif any(not isinstance(item, str) for item in concepts):
        errors.append(f"{path}: field 'concepts' expected list[string]")
    elif len(set(concepts)) != len(concepts):
        errors.append(f"{path}: field 'concepts' contains duplicates")
    if data.get("difficulty") not in ALLOWED_DIFFICULTIES:
        errors.append(f"{path}: field 'difficulty' expected beginner or intermediate")

    infrastructure = data.get("infrastructure_tests", [])
    if not isinstance(infrastructure, list) or any(
        not isinstance(item, str) for item in infrastructure
    ):
        errors.append(f"{path}: field 'infrastructure_tests' expected list[string]")
    else:
        top_level_tests = _top_level_test_functions(test_path)
        for name in infrastructure:
            if name not in top_level_tests:
                errors.append(
                    f"{path}: field 'infrastructure_tests' unknown test function '{name}'"
                )
    return errors


def _validate_hints_yaml(path: Path, data: dict[str, Any]) -> list[str]:
    errors = _reject_unknown(path, data, {"hints"})
    hints = data.get("hints")
    if not isinstance(hints, list) or not hints:
        return [*errors, f"{path}: field 'hints' expected non-empty list"]
    seen_levels: set[int] = set()
    for index, hint in enumerate(hints):
        if not isinstance(hint, dict):
            errors.append(f"{path}: field 'hints[{index}]' expected mapping")
            continue
        errors.extend(_reject_unknown(path, hint, {"level", "category", "text"}))
        level = hint.get("level")
        if not isinstance(level, int) or level < 1:
            errors.append(
                f"{path}: field 'hints[{index}].level' expected positive integer"
            )
        elif level in seen_levels:
            errors.append(
                f"{path}: field 'hints[{index}].level' duplicate level {level}"
            )
        else:
            seen_levels.add(level)
        category = hint.get("category", "concept")
        if category not in ALLOWED_HINT_CATEGORIES:
            errors.append(
                f"{path}: field 'hints[{index}].category' expected one of {sorted(ALLOWED_HINT_CATEGORIES)}"
            )
        if not isinstance(hint.get("text"), str) or not hint["text"]:
            errors.append(
                f"{path}: field 'hints[{index}].text' expected non-empty string"
            )
    return errors


def _validate_no_unlisted_lessons(
    root: Path, lesson_refs: set[tuple[str, str]]
) -> list[str]:
    errors: list[str] = []
    for lesson_yaml in (root / "lessons").glob("*/*/lesson.yaml"):
        track_id = lesson_yaml.parent.parent.name
        lesson_id = lesson_yaml.parent.name
        if (track_id, lesson_id) not in lesson_refs:
            errors.append(
                f"{lesson_yaml.parent}: lesson exists under lessons/ but is not listed in curriculum.yaml"
            )
    return errors


def _validate_root_collects_no_solutions(root: Path) -> list[str]:
    completed = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q"],
        cwd=root,
        text=True,
        capture_output=True,
        check=False,
    )
    output = completed.stdout + completed.stderr
    if completed.returncode != 0:
        return [f"root pytest collection failed:\n{output}"]
    if "solutions" in output.replace("\\", "/"):
        return ["root pytest collection includes solutions/"]
    return []


def _validate_unsolved_state(
    lesson_dir: Path, metadata: dict[str, Any], outcome: Any
) -> list[str]:
    state = metadata["unsolved_state"]
    infrastructure = set(metadata.get("infrastructure_tests", []))
    learner_failures = [
        node
        for node in outcome.failing_nodes
        if node.split(".")[-1] not in infrastructure
    ]
    if state == "test-fail":
        if outcome.returncode == 0:
            return [f"{lesson_dir}: starter unexpectedly passes all tests"]
        if outcome.import_or_collection_error:
            return [
                f"{lesson_dir}: expected assertion failure, got import or collection error"
            ]
        if not learner_failures:
            return [f"{lesson_dir}: expected at least one pedagogical test failure"]
    if state == "import-fail" and not outcome.import_or_collection_error:
        return [f"{lesson_dir}: expected import or collection error"]
    return []


def _validate_solved_state(root: Path) -> list[str]:
    errors: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp) / "project"
        shutil.copytree(
            root,
            tmp_root,
            ignore=shutil.ignore_patterns(
                ".git",
                "__pycache__",
                ".pytest_cache",
                ".ruff_cache",
                ".pylearn",
                ".venv",
            ),
        )
        for lesson in iter_lessons(tmp_root):
            source = (
                tmp_root
                / "solutions"
                / lesson.track_id
                / lesson.lesson_id
                / "lesson.py"
            )
            target = (
                tmp_root / "lessons" / lesson.track_id / lesson.lesson_id / "lesson.py"
            )
            shutil.copyfile(source, target)
            outcome = run_lesson_pytest(tmp_root, target.parent)
            if not outcome.passed:
                errors.append(
                    f"{target.parent}: solved-state tests failed:\n{outcome.stdout}{outcome.stderr}"
                )
    return errors


def _top_level_test_functions(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    }


if __name__ == "__main__":
    raise SystemExit(main())
