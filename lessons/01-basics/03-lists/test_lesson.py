import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_first_and_last_returns_edges():
    assert lesson.first_and_last(["red", "green", "blue"]) == ["red", "blue"]


def test_count_even_counts_only_even_numbers():
    assert lesson.count_even([1, 2, 3, 4, 6]) == 3
