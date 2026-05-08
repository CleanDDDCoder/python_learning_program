import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_unique_sorted_removes_duplicates():
    assert lesson.unique_sorted([3, 1, 3, 2]) == [1, 2, 3]


def test_overlap_returns_shared_values_sorted():
    assert lesson.overlap(["a", "b", "c"], ["b", "d", "a"]) == ["a", "b"]
