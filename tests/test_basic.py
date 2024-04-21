import asyncio
import pytest
from drape.queue import InMemoryQueue
from drape.task import Task


@pytest.mark.asyncio
async def test_queue_roundtrip():
    q = InMemoryQueue()
    await q.put(Task(payload="x"))
    t = await q.get()
    assert t.payload == "x"
