import asyncio
import pytest
from drape.queue import InMemoryQueue
from drape.pool import WorkerPool
from drape.task import Task


@pytest.mark.asyncio
async def test_pool_handles_all():
    q = InMemoryQueue()
    done = []
    async def h(t):
        done.append(t.payload)
    pool = WorkerPool(q, h, size=2)
    await pool.start()
    for i in range(5):
        await q.put(Task(payload=i))
    await pool.stop(drain=True)
    assert sorted(done) == [0,1,2,3,4]
