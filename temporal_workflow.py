
from datetime import timedelta

from temporalio import workflow

from temporal_models import (
    CrawlerPipelineInput,
    PipelineResult
)

with workflow.unsafe.imports_passed_through():
    from temporal_activities import (
        run_web_crawler,
        validate_json_output
    )


@workflow.defn
class BooksCrawlerPipelineWorkflow:
    """
    Temporal Workflow that orchestrates the crawler data pipeline.
    """

    @workflow.run
    async def run(self, input_data: CrawlerPipelineInput) -> PipelineResult:
        crawler_result = await workflow.execute_activity(
            run_web_crawler,
            input_data,
            start_to_close_timeout=timedelta(minutes=30)
        )

        validation_result = await workflow.execute_activity(
            validate_json_output,
            input_data,
            start_to_close_timeout=timedelta(minutes=5)
        )

        return PipelineResult(
            crawler_result=crawler_result,
            validation_result=validation_result
        )