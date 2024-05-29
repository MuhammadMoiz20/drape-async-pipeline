import pytest
from drape.queue import InMemoryQueue
from drape.pool import WorkerPool
from drape.task import Task


@pytest.mark.asyncio
async def test_pool_ctx_manager():
    q = InMemoryQueue()
    done = []
    async def h(t): done.append(1)
    async with WorkerPool(q, h, size=2):
        await q.put(Task(payload=1))
        await q.put(Task(payload=2))
    assert sum(done) == 2
