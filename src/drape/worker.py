import asyncio
import logging
import random
from typing import Awaitable, Callable
from .queue import InMemoryQueue

SHUTDOWN = object()
from .task import Task
from .metrics import metrics

log = logging.getLogger(__name__)
Handler = Callable[[Task], Awaitable[None]]


class Worker:
    def __init__(self, queue: InMemoryQueue, handler: Handler, max_retries: int = 3, dlq=None, rate_limit=None):
        self.queue = queue
        self.handler = handler
        self.max_retries = max_retries
        self.dlq = dlq
        self.rate_limit = rate_limit
        self._task: asyncio.Task | None = None

    @staticmethod
    def _backoff_seconds(attempt: int) -> float:
        import os
        scale = float(os.environ.get('DRAPE_BACKOFF_SCALE', '1.0'))
        return (min(2 ** attempt, 30) + random.random()) * scale

    async def _backoff(self, attempt: int) -> None:
        await asyncio.sleep(self._backoff_seconds(attempt))

    async def run(self):
        while True:
            t = await self.queue.get()
            if t is SHUTDOWN:
                return
            try:
                if self.rate_limit: await self.rate_limit.acquire()
                with metrics.timing('task'):
                    await self.handler(t)
                metrics.inc('task.ok')
            except asyncio.CancelledError:
                raise
            except Exception as e:
                log.exception("task %s failed (attempt %d): %s", t.id, t.attempts, e)
                metrics.inc('task.fail')
                t.attempts += 1
                if t.attempts <= self.max_retries:
                    await self._backoff(t.attempts)
                    await self.queue.put(t)
                elif self.dlq is not None:
                    await self.dlq.put(t)

    def start(self) -> asyncio.Task:
        self._task = asyncio.create_task(self.run())
        return self._task
