
from dataclasses import dataclass


@dataclass
class CrawlerPipelineInput:
    project_folder: str
    crawler_script: str = "main.py"
    output_file: str = "books_data.json"


@dataclass
class CrawlerRunResult:
    message: str
    output_file: str


@dataclass
class ValidationResult:
    message: str
    total_books: int
    output_file: str


@dataclass
class PipelineResult:
    crawler_result: CrawlerRunResult
    validation_result: ValidationResult