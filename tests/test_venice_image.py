from pathlib import Path

from src.ai.venice_image_client import VeniceImageClient
from src.config.settings import (
    VENICE_API_KEY,
    DEFAULT_IMAGE_MODEL,
)


def main():

    client = VeniceImageClient(
        VENICE_API_KEY,
        DEFAULT_IMAGE_MODEL,
    )

    prompt = """
A cinematic wide shot of a boy sailing alone on a calm blue ocean,
golden sunrise,
volumetric lighting,
photorealistic,
ultra detailed,
8k,
masterpiece
"""

    output = (
        Path("output")
        / "images"
        / "scene_001.png"
    )

    client.generate_image(
        prompt,
        output,
    )

    print("\n✅ Image saved to\n")
    print(output.resolve())


if __name__ == "__main__":
    main()