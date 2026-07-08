from pathlib import Path
import json

from ai.gemini_client import GeminiClient
from models import Storyboard


class Director:

    def __init__(self, api_key: str):

        self.client = GeminiClient(api_key)

        self.project_root = Path(__file__).resolve().parents[2]

    def generate_storyboard(
        self,
        lyrics: str,
    ) -> Storyboard:

        storyboard_json = self.client.generate_storyboard(
            lyrics
        )

        storyboard = Storyboard.model_validate_json(
            storyboard_json
        )

        return storyboard

    def save_storyboard(
        self,
        storyboard: Storyboard,
    ):

        output = self.project_root / "output"

        output.mkdir(exist_ok=True)

        (output / "storyboard.json").write_text(
            json.dumps(
                storyboard.model_dump(),
                indent=4,
            ),
            encoding="utf-8",
        )