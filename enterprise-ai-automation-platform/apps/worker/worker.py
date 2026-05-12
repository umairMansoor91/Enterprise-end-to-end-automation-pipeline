"""Async worker for event-driven automation tasks."""
import asyncio
import json
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("worker")

async def process_event(event: dict[str, str]) -> None:
    logger.info("processing_event=%s", json.dumps(event))

async def main() -> None:
    logger.info("worker_started")
    while True:
      await process_event({"type": "workflow.triggered", "workflow_id": "wf_1"})
      await asyncio.sleep(5)

if __name__ == '__main__':
    asyncio.run(main())
