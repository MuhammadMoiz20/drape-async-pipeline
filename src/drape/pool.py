import asyncio
from .queue import InMemoryQueue
from .worker import Worker, Handler


class WorkerPool:
    def __init__(self, queue: InMemoryQueue, handler: Handler, size: int = 4):
        self.queue = queue
        self.handler = handler
        self.size = size
        self._workers: list[Worker] = []

    async def start(self):
        for _ in range(self.size):
            w = Worker(self.queue, self.handler)
            self._workers.append(w)
            w.start()

    async def stop(self):
        for w in self._workers:
            if w._task: w._task.cancel()
        await asyncio.gather(*[w._task for w in self._workers], return_exceptions=True)
