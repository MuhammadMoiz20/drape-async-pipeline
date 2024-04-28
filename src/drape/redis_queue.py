import asyncio
import json
from .task import Task

try:
    import redis.asyncio as aioredis
except ImportError:
    aioredis = None


class RedisQueue:
    def __init__(self, url: str = "redis://localhost:6379/0", key: str = "drape:tasks"):
        if aioredis is None:
            raise RuntimeError("install with [redis] extra")
        self._r = aioredis.from_url(url)
        self.key = key

    async def put(self, task: Task) -> None:
        await self._r.rpush(self.key, json.dumps({"id": task.id, "payload": task.payload, "attempts": task.attempts}))

    async def get(self) -> Task:
        _, data = await self._r.blpop(self.key)
        d = json.loads(data)
        return Task(id=d["id"], payload=d["payload"], attempts=d["attempts"])
