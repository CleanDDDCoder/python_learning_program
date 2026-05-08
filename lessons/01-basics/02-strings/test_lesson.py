import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_normalize_name_trims_and_titles():
    assert lesson.normalize_name("  ada lovelace ") == "Ada Lovelace"


def test_initials_returns_uppercase_letters():
    assert lesson.initials("ada lovelace") == "AL"
    assert lesson.initials("Grace Hopper") == "GH"
