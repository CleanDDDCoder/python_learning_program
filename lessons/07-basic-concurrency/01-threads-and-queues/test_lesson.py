import importlib.util
from pathlib import Path
from queue import Queue

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


def test_drain_queue_returns_items_without_sleeping():
    queue = Queue()
    queue.put("alpha")
    queue.put("beta")
    assert lesson.drain_queue(queue) == ["alpha", "beta"]
    assert queue.empty()


def test_mark_all_done_consumes_and_counts_items():
    queue = Queue()
    queue.put(1)
    queue.put(2)
    assert lesson.mark_all_done(queue) == 2
    queue.join()
