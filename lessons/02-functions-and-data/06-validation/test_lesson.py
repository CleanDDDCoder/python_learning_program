import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_clamp_limits_to_range():
    assert lesson.clamp(10, 1, 5) == 5
    assert lesson.clamp(-2, 1, 5) == 1
    assert lesson.clamp(3, 1, 5) == 3


def test_require_non_empty_returns_clean_text():
    assert lesson.require_non_empty(" hello ") == "hello"


def test_require_non_empty_rejects_blank_text():
    with pytest.raises(ValueError, match="text is required"):
        lesson.require_non_empty("   ")
