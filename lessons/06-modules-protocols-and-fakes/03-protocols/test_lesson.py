import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


class RecordingNotifier:
    def __init__(self, accepted=True):
        self.accepted = accepted
        self.messages = []

    def notify(self, message):
        self.messages.append(message)
        return self.accepted


def test_notify_all_uses_protocol_method_and_observable_side_effects():
    first = RecordingNotifier()
    second = RecordingNotifier()
    assert lesson.notify_all([first, second], "Build finished") is True
    assert first.messages == ["Build finished"]
    assert second.messages == ["Build finished"]


def test_notify_all_returns_false_when_any_notifier_rejects():
    assert (
        lesson.notify_all([RecordingNotifier(), RecordingNotifier(False)], "Stop")
        is False
    )
