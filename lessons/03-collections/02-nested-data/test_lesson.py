import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_total_inventory_adds_quantities():
    items = [{"name": "pencil", "quantity": 3}, {"name": "notebook", "quantity": 5}]
    assert lesson.total_inventory(items) == 8


def test_names_by_role_filters_users():
    users = [{"name": "Ada", "role": "admin"}, {"name": "Lin", "role": "student"}]
    assert lesson.names_by_role(users, "student") == ["Lin"]
