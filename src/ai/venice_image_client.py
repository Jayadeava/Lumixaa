from pathlib import Path
from base64 import b64decode

from requests import post


class VeniceImageClient:

    BASE_URL = "https://api.venice.ai/api/v1/images/generations"

    def __init__(
        self,
        api_key: str,
        model: str,
    ):

        self.api_key = api_key
        self.model = model

    def generate_image(
        self,
        prompt: str,
        output_path: Path,
        size: str = "1024x1024",
    ) -> Path:

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "prompt": prompt,
            "size": size,
            "response_format": "b64_json",
        }

        response = post(
            self.BASE_URL,
            headers=headers,
            json=payload,
            timeout=300,
        )

        if response.status_code != 200:

            print("\n========== VENICE IMAGE ERROR ==========")
            print(response.text)
            print("========================================\n")

            raise RuntimeError(
                f"Venice Image API Error ({response.status_code})"
            )

        image_b64 = response.json()["data"][0]["b64_json"]

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_path.write_bytes(
            b64decode(image_b64)
        )

        return output_path