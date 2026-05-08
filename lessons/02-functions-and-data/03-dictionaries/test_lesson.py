import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_get_email_reads_dictionary_key():
    assert (
        lesson.get_email({"name": "Ada", "email": "ada@example.com"})
        == "ada@example.com"
    )


def test_count_roles_groups_by_role():
    users = [{"role": "admin"}, {"role": "student"}, {"role": "student"}]
    assert lesson.count_roles(users) == {"admin": 1, "student": 2}
