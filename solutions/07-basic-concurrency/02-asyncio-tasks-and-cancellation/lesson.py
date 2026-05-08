import asyncio


async def gather_values(coros):
    return list(await asyncio.gather(*coros))


async def cancel_and_confirm(task):
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        return True
    return False
