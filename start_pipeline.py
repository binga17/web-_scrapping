
import asyncio
from datetime import datetime

from temporalio.client import Client

from temporal_settings import (
    TEMPORAL_SERVER,
    TASK_QUEUE,
    WORKFLOW_ID
)

from temporal_models import CrawlerPipelineInput
from temporal_workflow import BooksCrawlerPipelineWorkflow


async def main():
    client = await Client.connect(TEMPORAL_SERVER)

    pipeline_input = CrawlerPipelineInput(
        project_folder="/Users/binga17/Desktop/Web Scrapping"
    )

    unique_workflow_id = WORKFLOW_ID + "-" + datetime.now().strftime("%Y%m%d-%H%M%S")

    result = await client.execute_workflow(
        BooksCrawlerPipelineWorkflow.run,
        pipeline_input,
        id=unique_workflow_id,
        task_queue=TASK_QUEUE
    )

    print("Pipeline completed successfully.")
    print("Workflow ID:", unique_workflow_id)
    print("Crawler message:", result.crawler_result.message)
    print("Output file:", result.crawler_result.output_file)
    print("Validation message:", result.validation_result.message)
    print("Total books scraped:", result.validation_result.total_books)


if __name__ == "__main__":
    asyncio.run(main())