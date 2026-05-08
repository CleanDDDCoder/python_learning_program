import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_circle_area_uses_math_pi():
    assert lesson.circle_area(2) == pytest.approx(12.566370614359172)


def test_parse_json_returns_dictionary():
    assert lesson.parse_json('{"language": "Python"}') == {"language": "Python"}
