"""Scheduler for periodic workflow and reminder triggers."""
import asyncio
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("scheduler")

async def tick() -> None:
    logger.info("scheduler_tick task=workflow.reconcile")

async def main() -> None:
    logger.info("scheduler_started")
    while True:
        await tick()
        await asyncio.sleep(60)

if __name__ == '__main__':
    asyncio.run(main())
