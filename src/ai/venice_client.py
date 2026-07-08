from requests import post


class VeniceClient:

    BASE_URL = "https://api.venice.ai/api/v1/chat/completions"

    def __init__(self, api_key: str, model: str):

        self.api_key = api_key
        self.model = model

    def review_storyboard(self, prompt: str) -> str:

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            "temperature": 0.2,
            "max_tokens": 4096,
        }

        response = post(
            self.BASE_URL,
            headers=headers,
            json=payload,
            timeout=120,
        )

        if response.status_code != 200:

            print("\n========== VENICE ERROR ==========")
            print(response.text)
            print("==================================\n")

            raise RuntimeError(
                f"Venice API Error ({response.status_code})"
            )

        content = response.json()["choices"][0]["message"]["content"].strip()

        # ------------------------------------
        # Remove Markdown code fences
        # ------------------------------------

        if content.startswith("```json"):
            content = content[7:]

        if content.startswith("```"):
            content = content[3:]

        if content.endswith("```"):
            content = content[:-3]

        return content.strip()