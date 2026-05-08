import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_square_all_transforms_each_number():
    assert lesson.square_all([1, 2, 4]) == [1, 4, 16]


def test_short_words_filters_by_length():
    assert lesson.short_words(["ant", "beetle", "cat"], 3) == ["ant", "cat"]
