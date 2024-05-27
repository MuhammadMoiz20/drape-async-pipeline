import asyncio
from .queue import InMemoryQueue
from .worker import Worker, Handler, SHUTDOWN


class WorkerPool:
    def __init__(self, queue: InMemoryQueue, handler: Handler, size: int = 4, dlq=None, max_retries: int = 3):
        self.queue = queue
        self.handler = handler
        self.size = size
        self.dlq = dlq
        self.max_retries = max_retries
        self._workers: list[Worker] = []

    async def start(self):
        for _ in range(self.size):
            w = Worker(self.queue, self.handler, max_retries=self.max_retries, dlq=self.dlq)
            self._workers.append(w)
            w.start()

    async def stop(self, drain: bool = False):
        if drain:
            # wait for queue to empty
            while self.queue.qsize() > 0:
                await asyncio.sleep(0.05)
        for _ in self._workers:
            await self.queue.put(SHUTDOWN)
        await asyncio.gather(*[w._task for w in self._workers if w._task], return_exceptions=True)

    async def __aenter__(self):
        await self.start()
        return self

    async def __aexit__(self, *a):
        await self.stop(drain=True)
