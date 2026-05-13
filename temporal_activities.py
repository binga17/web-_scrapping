
import os
import sys
import json
import subprocess

from temporalio import activity

from temporal_models import (
    CrawlerPipelineInput,
    CrawlerRunResult,
    ValidationResult
)


@activity.defn
def run_web_crawler(input_data: CrawlerPipelineInput) -> CrawlerRunResult:
    """
    This activity runs the existing web crawler script using subprocess.
    """

    project_folder = input_data.project_folder
    crawler_script = input_data.crawler_script
    output_file = input_data.output_file

    crawler_script_path = os.path.join(project_folder, crawler_script)
    output_file_path = os.path.join(project_folder, output_file)

    activity.logger.info("Starting the web crawler activity...")
    activity.logger.info(f"Project folder: {project_folder}")
    activity.logger.info(f"Crawler script: {crawler_script_path}")

    try:
        result = subprocess.run(
            [sys.executable, crawler_script_path],
            cwd=project_folder,
            capture_output=True,
            text=True,
            check=True
        )

        activity.logger.info("Crawler finished successfully.")
        activity.logger.info(result.stdout)

        return CrawlerRunResult(
            message="Web crawler completed successfully.",
            output_file=output_file_path
        )

    except subprocess.CalledProcessError as error:
        activity.logger.error("Crawler failed.")
        activity.logger.error(error.stderr)

        raise RuntimeError(
            f"Web crawler failed. Error: {error.stderr}"
        )


@activity.defn
def validate_json_output(input_data: CrawlerPipelineInput) -> ValidationResult:
    """
    This activity validates that books_data.json exists,
    is readable JSON, and contains book records.
    """

    project_folder = input_data.project_folder
    output_file = input_data.output_file

    output_file_path = os.path.join(project_folder, output_file)

    activity.logger.info("Starting JSON validation activity...")
    activity.logger.info(f"Checking file: {output_file_path}")

    if not os.path.exists(output_file_path):
        raise FileNotFoundError(
            f"Output JSON file was not found: {output_file_path}"
        )

    with open(output_file_path, "r", encoding="utf-8") as json_file:
        books_data = json.load(json_file)

    if not isinstance(books_data, list):
        raise ValueError("The JSON output is not a list of book records.")

    total_books = len(books_data)

    if total_books == 0:
        raise ValueError("The JSON output file exists, but it contains no books.")

    activity.logger.info(f"JSON validation successful. Total books: {total_books}")

    return ValidationResult(
        message="JSON file validated successfully.",
        total_books=total_books,
        output_file=output_file_path
    )