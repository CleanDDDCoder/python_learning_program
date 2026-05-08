import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_read_nonempty_lines_skips_blank_lines(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("alpha\n\n beta \n", encoding="utf-8")
    assert lesson.read_nonempty_lines(path) == ["alpha", "beta"]


def test_first_line_returns_first_line_without_newline(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("first\nsecond\n", encoding="utf-8")
    assert lesson.first_line(path) == "first"
