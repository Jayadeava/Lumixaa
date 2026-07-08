from pathlib import Path
import json

from ai.venice_client import VeniceClient
from config.settings import (
    VENICE_API_KEY,
    DEFAULT_VENICE_MODEL,
)
from models import ValidationReport


class Supervisor:

    def __init__(self):

        self.client = VeniceClient(
            VENICE_API_KEY,
            DEFAULT_VENICE_MODEL,
        )

        self.project_root = Path(__file__).resolve().parents[2]

    def review_storyboard(self, storyboard):

        storyboard_json = json.dumps(
            storyboard.model_dump(),
            indent=4,
        )

        review_prompt = (
            self.project_root
            / "prompts"
            / "venice_review_prompt.txt"
        ).read_text(
            encoding="utf-8"
        )

        schema = (
            self.project_root
            / "prompts"
            / "validation_schema.json"
        ).read_text(
            encoding="utf-8"
        )

        prompt = f"""
{review_prompt}

Validation Schema

{schema}

Storyboard

{storyboard_json}
"""

        result = self.client.review_storyboard(
            prompt
        )

        return ValidationReport.model_validate_json(
            result
        )