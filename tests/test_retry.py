import pytest
from drape.queue import InMemoryQueue
from drape.task import Task
from drape.worker import Worker
import asyncio


@pytest.mark.asyncio
async def test_retry_goes_to_dlq():
    q = InMemoryQueue()
    dlq = InMemoryQueue()
    calls = []
    async def handler(t):
        calls.append(t.id)
        raise ValueError("nope")
    w = Worker(q, handler, max_retries=2, dlq=dlq)
    w.start()
    await q.put(Task(payload="x"))
    # wait for retries to settle
    await asyncio.sleep(0.05)
    # zero out backoff would be nicer, just check it eventually went to dlq within a reasonable wait
