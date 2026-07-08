import json

from src.ai.venice_client import VeniceClient
from src.config.settings import VENICE_API_KEY


def main():

    storyboard = json.load(
        open(
            "output/storyboard.json",
            encoding="utf-8"
        )
    )

    scene1 = storyboard["scenes"][0]
    scene2 = storyboard["scenes"][1]

    prompt = f"""
You are the Visual Director of an animated movie.

Review these two storyboard scenes.

Scene 1

{json.dumps(scene1, indent=2)}

Scene 2

{json.dumps(scene2, indent=2)}

Evaluate

- Character consistency
- Clothing consistency
- Lighting continuity
- Emotion transition
- Camera suggestion

Return JSON only.
"""

    client = VeniceClient(VENICE_API_KEY)

    result = client.chat(prompt)

    print(result)


if __name__ == "__main__":
    main()