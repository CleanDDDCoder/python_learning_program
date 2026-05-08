import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_has_prefix_returns_boolean_result():
    assert lesson.has_prefix("pytest", "py") is True
    assert lesson.has_prefix("pytest", "go") is False


def test_item_count_matches_length():
    assert lesson.item_count(["red", "blue"]) == 2
