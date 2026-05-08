import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_add_tax_adds_decimal_rate():
    assert lesson.add_tax(100, 0.08) == 108


def test_is_even_distinguishes_even_and_odd():
    assert lesson.is_even(8) is True
    assert lesson.is_even(9) is False
