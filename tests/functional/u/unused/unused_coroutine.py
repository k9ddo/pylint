"""A bare call loses its coroutine."""
# pylint: disable=missing-function-docstring,missing-class-docstring,too-few-public-methods
import asyncio


async def save():
    print("saved")


async def stream():
    yield 1


class Worker:
    async def run(self):
        await save()


async def main():
    save()  # [unused-coroutine]
    Worker().run()  # [unused-coroutine]
    await save()
    task = save()
    await task
    await asyncio.gather(save())
    stream()
