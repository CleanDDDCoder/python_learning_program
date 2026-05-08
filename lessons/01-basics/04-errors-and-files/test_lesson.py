import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_safe_divide_returns_result():
    assert lesson.safe_divide(10, 2) == 5


def test_safe_divide_rejects_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        lesson.safe_divide(10, 0)


def test_parse_int_returns_none_for_invalid_text():
    assert lesson.parse_int("42") == 42
    assert lesson.parse_int("nope") is None
