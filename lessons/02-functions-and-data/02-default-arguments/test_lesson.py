import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_format_name_uses_optional_last_name():
    assert lesson.format_name("Ada", "Lovelace") == "Ada Lovelace"
    assert lesson.format_name("Prince") == "Prince"


def test_repeat_word_uses_default_count():
    assert lesson.repeat_word("go") == ["go", "go"]
    assert lesson.repeat_word("py", 3) == ["py", "py", "py"]
