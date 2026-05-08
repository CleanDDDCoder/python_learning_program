import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_sum_numbers_accumulates_values():
    assert lesson.sum_numbers([2, 3, 5]) == 10


def test_countdown_includes_zero():
    assert lesson.countdown(3) == [3, 2, 1, 0]
