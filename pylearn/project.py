"""Project and curriculum helpers shared by the CLI and CI checks."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import yaml
except ModuleNotFoundError:
    yaml = None


END_OF_CURRICULUM_MESSAGE = "You've completed the curriculum. Nice work."


@dataclass(frozen=True)
class LessonRef:
    """A lesson listed in curriculum order."""

    track_id: str
    lesson_id: str
    title: str

    @property
    def canonical_id(self) -> str:
        """Return the stable learner-facing lesson identifier."""
        return f"{self.track_id}/{self.lesson_id}"


def find_project_root(start: Path | None = None) -> Path:
    """Find the nearest ancestor containing ``curriculum.yaml``."""
    current = (start or Path.cwd()).resolve()
    for candidate in (current, *current.parents):
        if (candidate / "curriculum.yaml").is_file():
            return candidate
    msg = "Could not find curriculum.yaml from the current directory."
    raise FileNotFoundError(msg)


def load_yaml(path: Path) -> Any:
    """Load YAML from a file, returning ``None`` for an empty document."""
    with path.open("r", encoding="utf-8") as handle:
        text = handle.read()
    if yaml is not None:
        return yaml.safe_load(text)
    return _load_mvp_yaml(path, text)


def load_curriculum(root: Path) -> dict[str, Any]:
    """Load the root curriculum file."""
    data = load_yaml(root / "curriculum.yaml")
    if not isinstance(data, dict):
        msg = "curriculum.yaml must contain a mapping."
        raise ValueError(msg)
    return data


def iter_lessons(root: Path) -> list[LessonRef]:
    """Return lessons in curriculum order."""
    curriculum = load_curriculum(root)
    lessons: list[LessonRef] = []
    for track in curriculum.get("tracks", []):
        track_id = track["id"]
        for lesson_id in track["lessons"]:
            lesson_meta = load_yaml(
                root / "lessons" / track_id / lesson_id / "lesson.yaml"
            )
            title = lesson_meta["title"]
            lessons.append(
                LessonRef(track_id=track_id, lesson_id=lesson_id, title=title)
            )
    return lessons


def normalize_lesson_id(root: Path, raw: str) -> str:
    """Normalize and validate a user-supplied MVP lesson identifier."""
    value = raw.replace("\\", "/").strip()
    if not value:
        msg = "Lesson identifier cannot be empty."
        raise ValueError(msg)
    if Path(value).is_absolute():
        msg = "Absolute lesson paths are not accepted."
        raise ValueError(msg)
    if value.startswith("lessons/"):
        value = value.removeprefix("lessons/")
    parts = value.split("/")
    if len(parts) != 2 or any(part in {"", ".", ".."} for part in parts):
        msg = "Use <track-id>/<lesson-id> or lessons/<track-id>/<lesson-id>."
        raise ValueError(msg)

    canonical = "/".join(parts)
    known = {lesson.canonical_id for lesson in iter_lessons(root)}
    if canonical not in known:
        msg = f"Unknown lesson: {canonical}"
        raise ValueError(msg)

    lesson_dir = (root / "lessons" / parts[0] / parts[1]).resolve()
    lessons_root = (root / "lessons").resolve()
    try:
        lesson_dir.relative_to(lessons_root)
    except ValueError as exc:
        msg = "Lesson path escapes the lessons directory."
        raise ValueError(msg) from exc
    if not lesson_dir.is_dir():
        msg = f"Lesson path does not exist: {canonical}"
        raise ValueError(msg)
    return canonical


def lesson_path(root: Path, canonical_id: str) -> Path:
    """Return the filesystem path for a canonical lesson id."""
    track_id, lesson_id = canonical_id.split("/", 1)
    return root / "lessons" / track_id / lesson_id


def _load_mvp_yaml(path: Path, text: str) -> Any:
    if path.name == "curriculum.yaml":
        return _load_curriculum_yaml(text)
    if path.name == "lesson.yaml":
        return _load_lesson_yaml(text)
    if path.name == "hints.yaml":
        return _load_hints_yaml(text)
    msg = f"PyYAML is not installed and no fallback parser exists for {path.name}."
    raise ValueError(msg)


def _load_curriculum_yaml(text: str) -> dict[str, Any]:
    result: dict[str, Any] = {"tracks": []}
    current_track: dict[str, Any] | None = None
    in_lessons = False
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("version:"):
            result["version"] = int(_scalar(stripped.split(":", 1)[1]))
            continue
        if stripped == "tracks:":
            continue
        if line.startswith("  - id:"):
            current_track = {"id": _scalar(stripped.split(":", 1)[1]), "lessons": []}
            result["tracks"].append(current_track)
            in_lessons = False
            continue
        if current_track is None:
            continue
        if line.startswith("    title:"):
            current_track["title"] = _scalar(stripped.split(":", 1)[1])
            continue
        if line.startswith("    difficulty:"):
            current_track["difficulty"] = _scalar(stripped.split(":", 1)[1])
            continue
        if stripped == "lessons:":
            in_lessons = True
            continue
        if in_lessons and line.startswith("      - "):
            current_track["lessons"].append(_scalar(stripped.removeprefix("- ")))
    return result


def _load_lesson_yaml(text: str) -> dict[str, Any]:
    result: dict[str, Any] = {}
    current_list: str | None = None
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()
        if not stripped:
            continue
        if not line.startswith(" ") and ":" in stripped:
            key, value = stripped.split(":", 1)
            value = value.strip()
            if value == "[]":
                result[key] = []
                current_list = None
            elif value:
                result[key] = _scalar(value)
                current_list = None
            else:
                result[key] = []
                current_list = key
            continue
        if current_list and line.startswith("  - "):
            result[current_list].append(_scalar(stripped.removeprefix("- ")))
    return result


def _load_hints_yaml(text: str) -> dict[str, Any]:
    hints: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()
        if not stripped or stripped == "hints:":
            continue
        if line.startswith("  - "):
            current = {}
            hints.append(current)
            key, value = stripped.removeprefix("- ").split(":", 1)
            current[key] = _scalar(value)
            continue
        if current is not None and line.startswith("    ") and ":" in stripped:
            key, value = stripped.split(":", 1)
            current[key] = _scalar(value)
    return {"hints": hints}


def _scalar(value: str) -> Any:
    value = value.strip()
    if value in {"", "[]"}:
        return [] if value == "[]" else ""
    if value.startswith('"') and value.endswith('"'):
        return value[1:-1]
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1]
    if value.isdecimal():
        return int(value)
    return value
