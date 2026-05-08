import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_first_three_returns_prefix():
    assert lesson.first_three([1, 2, 3, 4]) == [1, 2, 3]


def test_without_edges_removes_first_and_last():
    assert lesson.without_edges(["a", "b", "c", "d"]) == ["b", "c"]
