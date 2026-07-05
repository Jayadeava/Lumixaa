from src.ai.gemini_client import GeminiClient
from src.config.settings import GEMINI_API_KEY


def main():

    client = GeminiClient(GEMINI_API_KEY)

    result = client.generate(
        "Reply with exactly: Hello Lumixaa!"
    )

    print(result)


if __name__ == "__main__":
    main()