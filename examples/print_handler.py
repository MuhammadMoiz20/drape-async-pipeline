import asyncio
import random
from drape.task import Task


async def handler(task: Task):
    await asyncio.sleep(random.random() * 0.1)
    print(f"handled {task.id}: {task.payload}")
