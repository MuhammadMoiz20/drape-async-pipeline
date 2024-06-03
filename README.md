# drape-async-pipeline

tiny async task pipeline. inmemory + redis queues, worker pool with retry/dlq, metrics, rate limiting, simple scheduler.

## install
```
pip install -e ".[dev]"     # tests
pip install -e ".[redis]"   # redis backend
```

## quick start

```python
import asyncio
from drape.queue import InMemoryQueue
from drape.pool import WorkerPool
from drape.task import Task

async def handler(task):
    print(task.payload)

async def main():
    q = InMemoryQueue()
    async with WorkerPool(q, handler, size=4):
        for i in range(10):
            await q.put(Task(payload=i))

asyncio.run(main())
```

## docs
- [architecture](docs/architecture.md)

## design notes
- handlers are just `async def f(task)` - no class required
- exceptions trigger retry (exponential backoff) up to `max_retries`, then dlq if configured
- workers shut down via a sentinel pushed onto the queue
