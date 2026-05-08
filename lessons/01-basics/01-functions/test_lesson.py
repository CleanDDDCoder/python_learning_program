import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_hello_returns_hello_world():
    assert lesson.hello() == "Hello, World!"


def test_greet_uses_the_name():
    assert lesson.greet("Alice") == "Hello, Alice!"
    assert lesson.greet("Sam") == "Hello, Sam!"
