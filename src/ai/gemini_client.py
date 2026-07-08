from pathlib import Path

from google import genai


class GeminiClient:

    def __init__(self, api_key: str):

        self.client = genai.Client(api_key=api_key)

        self.project_root = Path(__file__).resolve().parents[2]

    def generate_storyboard(self, lyrics: str) -> str:

        system_prompt = (
            self.project_root
            / "prompts"
            / "storyboard_system.txt"
        ).read_text(
            encoding="utf-8"
        )

        schema = (
            self.project_root
            / "prompts"
            / "storyboard_schema.json"
        ).read_text(
            encoding="utf-8"
        )

        prompt = f"""
{system_prompt}

Return ONLY valid JSON.

JSON Schema

{schema}

Lyrics

{lyrics}
"""

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        return response.text.strip()