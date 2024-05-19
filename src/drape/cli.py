import argparse
import asyncio
import importlib
from .queue import InMemoryQueue
from .pool import WorkerPool


def main():
    from .logging_setup import setup
    setup()
    p = argparse.ArgumentParser(prog="drape")
    p.add_argument("--handler", required=True, help="module:fn")
    p.add_argument("--workers", type=int, default=4)
    args = p.parse_args()

    mod, fn = args.handler.split(":")
    handler = getattr(importlib.import_module(mod), fn)

    async def run():
        q = InMemoryQueue()
        pool = WorkerPool(q, handler, size=args.workers)
        await pool.start()
        try:
            await asyncio.Future()
        except KeyboardInterrupt:
            await pool.stop()

    asyncio.run(run())


if __name__ == "__main__":
    main()
