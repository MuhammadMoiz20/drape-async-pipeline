import asyncio
import logging
from typing import Awaitable, Callable
from .queue import InMemoryQueue
from .task import Task

log = logging.getLogger(__name__)
Handler = Callable[[Task], Awaitable[None]]


class Worker:
    def __init__(self, queue: InMemoryQueue, handler: Handler):
        self.queue = queue
        self.handler = handler
        self._task: asyncio.Task | None = None

    async def run(self):
        while True:
            t = await self.queue.get()
            try:
                await self.handler(t)
            except Exception as e:
                log.exception("task %s failed: %s", t.id, e)

    def start(self) -> asyncio.Task:
        self._task = asyncio.create_task(self.run())
        return self._task
