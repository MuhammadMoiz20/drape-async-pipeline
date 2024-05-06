# drape-async-pipeline

tiny task pipeline built on asyncio.

## install
```
pip install -e ".[dev]"
# optional, for redis-backed queue
pip install -e ".[redis]"
```

## use
```python
from drape.queue import InMemoryQueue
from drape.pool import WorkerPool

async def handler(task):
    print(task.payload)

q = InMemoryQueue()
pool = WorkerPool(q, handler, size=4)
await pool.start()
await q.put(Task(payload="hello"))
```

## features
- in-memory queue + redis-backed queue
- worker pool
- retry w/ exponential backoff
- dead-letter queue
- metrics
- cli runner
