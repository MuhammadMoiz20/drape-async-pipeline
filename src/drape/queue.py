import asyncio
from __future__ import annotations
from .task import Task


class InMemoryQueue:
    def __init__(self):
        self._q: asyncio.Queue[Task] = asyncio.Queue(maxsize=0)  # unbounded by default

    async def put(self, task: Task) -> None:
        await self._q.put(task)

    async def get(self) -> Task:
        return await self._q.get()

    def qsize(self) -> int:
        return self._q.qsize()
