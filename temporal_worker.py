
import asyncio
from concurrent.futures import ThreadPoolExecutor

from temporalio.client import Client
from temporalio.worker import Worker

from temporal_settings import TEMPORAL_SERVER, TASK_QUEUE
from temporal_workflow import BooksCrawlerPipelineWorkflow
from temporal_activities import (
    run_web_crawler,
    validate_json_output
)


async def main():
    client = await Client.connect(TEMPORAL_SERVER)

    worker = Worker(
        client,
        task_queue=TASK_QUEUE,
        workflows=[BooksCrawlerPipelineWorkflow],
        activities=[
            run_web_crawler,
            validate_json_output
        ],
        activity_executor=ThreadPoolExecutor(max_workers=5)
    )

    print("Temporal Worker is running...")
    print("Waiting for crawler pipeline tasks...")

    await worker.run()


if __name__ == "__main__":
    asyncio.run(main())