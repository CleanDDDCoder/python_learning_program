"""Starter code for asyncio tasks and cancellation."""


async def gather_values(coros):
    """Return values from awaitables in order."""
    # Your task: await the inputs concurrently and preserve order.
    for coro in coros:
        await coro
    return []


async def cancel_and_confirm(task):
    """Cancel a task and return True once cancellation is observed."""
    # Your task: request cancellation and await the task safely.
    return False
