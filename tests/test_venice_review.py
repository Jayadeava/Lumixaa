import json

from src.ai.venice_client import VeniceClient
from src.config.settings import (
    VENICE_API_KEY,
    DEFAULT_VENICE_MODEL,
)


def main():

    client = VeniceClient(
        VENICE_API_KEY,
        DEFAULT_VENICE_MODEL,
    )

    storyboard = {
        "scenes": [
            {
                "scene": 1,
                "start_time": "0s",
                "end_time": "8s",
                "description": "A lone cyclist rides peacefully along a coastal road during sunset.",
                "emotion": "Serenity"
            },
            {
                "scene": 2,
                "start_time": "8s",
                "end_time": "16s",
                "description": "A gigantic wave crashes over the cyclist and road.",
                "emotion": "Shock"
            }
        ]
    }

    schema = """
{
  "overall_score": 0,
  "overall_comments": [],
  "scenes": [
    {
      "scene": 1,
      "score": 0,
      "strengths": [],
      "issues": [],
      "suggestions": []
    }
  ]
}
"""

    prompt = f"""
You are a Hollywood Film Supervisor.

Review the storyboard.

Return ONLY valid JSON.

JSON Schema:

{schema}

Storyboard:

{json.dumps(storyboard, indent=4)}
"""

    print("\n========== REQUEST ==========")
    print("Model :", DEFAULT_VENICE_MODEL)
    print("=============================\n")

    reply = client.review_storyboard(prompt)

    print("\n========== RESPONSE ==========")
    print(reply)
    print("==============================\n")

    print("Trying to parse JSON...")

    parsed = json.loads(reply)

    print("✅ JSON Parsed Successfully\n")

    print(json.dumps(parsed, indent=4))


if __name__ == "__main__":
    main()