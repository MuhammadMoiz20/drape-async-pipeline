import asyncio
import time
from .queue import InMemoryQueue
from .task import Task


class DelayedScheduler:
    """schedule tasks for later (best-effort, in-process)"""

    def __init__(self, queue: InMemoryQueue):
        self.queue = queue
        self._pending: list[tuple[float, Task]] = []
        self._task: asyncio.Task | None = None

    async def submit_in(self, seconds: float, task: Task):
        self._pending.append((time.monotonic() + seconds, task))

    async def run(self):
        while True:
            await asyncio.sleep(0.1)
            now = time.monotonic()
            ready = [p for p in self._pending if p[0] <= now]
            self._pending = [p for p in self._pending if p[0] > now]
            for _, t in ready:
                await self.queue.put(t)

    def start(self):
        self._task = asyncio.create_task(self.run())
        return self._task
