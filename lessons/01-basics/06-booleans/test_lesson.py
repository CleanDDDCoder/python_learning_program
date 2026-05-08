import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_can_vote_uses_threshold():
    assert lesson.can_vote(18) is True
    assert lesson.can_vote(17) is False


def test_choose_label_returns_matching_text():
    assert lesson.choose_label(True) == "active"
    assert lesson.choose_label(False) == "inactive"
