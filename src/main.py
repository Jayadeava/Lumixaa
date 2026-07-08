from pathlib import Path

from src.config.settings import GEMINI_API_KEY
from src.core.director import Director


def main():

    project_root = Path(__file__).resolve().parents[1]

    lyrics = (
        project_root /
        "lyrics.txt"
    ).read_text(encoding="utf-8")

    director = Director(GEMINI_API_KEY)

    storyboard = director.generate_storyboard(lyrics)

    director.save_storyboard(storyboard)

    print("✅ Storyboard generated successfully")


if __name__ == "__main__":
    main()