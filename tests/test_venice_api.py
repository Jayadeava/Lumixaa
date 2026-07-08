from src.ai.venice_client import VeniceClient
from src.config.settings import (
    VENICE_API_KEY,
    DEFAULT_VENICE_MODEL
)


def main():

    client = VeniceClient(
        VENICE_API_KEY,
        DEFAULT_VENICE_MODEL
    )

    reply = client.chat(
        "Reply with exactly: Hello Lumixaa!"
    )

    print("\nAssistant:")
    print(reply)


if __name__ == "__main__":
    main()