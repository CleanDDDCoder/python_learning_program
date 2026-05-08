import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_add_uses_both_parameters():
    assert lesson.add(2, 3) == 5
    assert lesson.add(-1, 1) == 0


def test_describe_person_uses_name_and_age():
    assert lesson.describe_person("Ada", 36) == "Ada is 36 years old."
