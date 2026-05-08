import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        pytest.param(100, "pass", id="perfect-score"),
        pytest.param(70, "pass", id="threshold-score"),
        pytest.param(69, "retry", id="below-threshold"),
    ],
)
def test_grade_label_uses_threshold(score, expected):
    assert lesson.grade_label(score) == expected
