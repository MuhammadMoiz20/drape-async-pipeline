import asyncio
import urllib.request
from drape.task import Task


async def handler(task: Task):
    url = task.payload
    loop = asyncio.get_event_loop()
    body = await loop.run_in_executor(None, lambda: urllib.request.urlopen(url, timeout=5).read())
    print(f"{url}: {len(body)} bytes")
