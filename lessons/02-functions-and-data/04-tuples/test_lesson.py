import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_unpack_point_formats_coordinates():
    assert lesson.unpack_point((3, 4)) == "x=3, y=4"


def test_swap_returns_reversed_tuple():
    assert lesson.swap(("left", "right")) == ("right", "left")
