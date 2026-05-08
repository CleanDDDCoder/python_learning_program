import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_require_positive_returns_positive_number():
    assert lesson.require_positive(4) == 4


def test_require_positive_rejects_zero():
    with pytest.raises(ValueError, match="positive"):
        lesson.require_positive(0)


def test_safe_lookup_returns_none_for_missing_key():
    assert lesson.safe_lookup({"a": 1}, "a") == 1
    assert lesson.safe_lookup({"a": 1}, "b") is None
