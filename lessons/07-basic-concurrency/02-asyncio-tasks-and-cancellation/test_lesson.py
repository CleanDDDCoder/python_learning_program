import asyncio
import importlib.util
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("lesson.py")
_SPEC = importlib.util.spec_from_file_location("lesson_under_test", _MODULE_PATH)
lesson = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(lesson)


async def value_after_checkpoint(value):
    await asyncio.sleep(0)
    return value


async def wait_forever(event):
    await event.wait()


def test_gather_values_preserves_order_without_arbitrary_sleep():
    async def scenario():
        return await lesson.gather_values(
            [value_after_checkpoint("a"), value_after_checkpoint("b")]
        )

    assert asyncio.run(scenario()) == ["a", "b"]


def test_cancel_and_confirm_observes_cancellation():
    async def scenario():
        event = asyncio.Event()
        task = asyncio.create_task(wait_forever(event))
        await asyncio.sleep(0)
        return await lesson.cancel_and_confirm(task)

    assert asyncio.run(scenario()) is True
