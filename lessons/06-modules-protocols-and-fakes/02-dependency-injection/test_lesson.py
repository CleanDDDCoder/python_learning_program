import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


class FakeSender:
    def __init__(self):
        self.sent = []

    def send(self, address, message):
        self.sent.append((address, message))
        return "queued"


def test_send_welcome_uses_injected_sender_and_records_side_effect():
    sender = FakeSender()
    result = lesson.send_welcome({"email": "ada@example.com", "name": "Ada"}, sender)
    assert result == "queued"
    assert sender.sent == [("ada@example.com", "Welcome, Ada!")]
