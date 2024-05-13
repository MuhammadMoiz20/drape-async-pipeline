import asyncio
import pytest
from drape.queue import InMemoryQueue
from drape.scheduler import DelayedScheduler
from drape.task import Task


@pytest.mark.asyncio
async def test_delayed():
    q = InMemoryQueue()
    s = DelayedScheduler(q)
    s.start()
    await s.submit_in(0.05, Task(payload="x"))
    t = await asyncio.wait_for(q.get(), timeout=1.0)
    assert t.payload == "x"
