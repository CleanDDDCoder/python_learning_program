import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_dollars_to_euros_uses_approximate_float_comparison():
    assert lesson.dollars_to_euros(10, 0.93) == pytest.approx(9.3)


def test_average_returns_mean():
    assert lesson.average([1, 2, 2]) == pytest.approx(5 / 3)
