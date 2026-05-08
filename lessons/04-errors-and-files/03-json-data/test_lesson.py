import importlib.util
import json
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_user_name_from_json_parses_payload():
    assert lesson.user_name_from_json('{"name": "Ada", "score": 10}') == "Ada"


def test_to_json_record_serializes_dictionary():
    assert json.loads(lesson.to_json_record("Lin", 7)) == {"name": "Lin", "score": 7}
