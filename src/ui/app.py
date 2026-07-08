from pathlib import Path
import sys
import traceback
import inspect

import streamlit as st

# --------------------------------------------------
# Add /src to Python Path
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SRC_DIR = PROJECT_ROOT / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

# --------------------------------------------------

from config.settings import GEMINI_API_KEY
from core.lumixa_studio import LumixaStudio

from ui.components.header import show_header

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Lumixa Studio",
    page_icon="🎬",
    layout="wide",
)

# --------------------------------------------------
# Header
# --------------------------------------------------

show_header()

# --------------------------------------------------
# Layout
# --------------------------------------------------

left, right = st.columns([2, 1])

with left:

    st.subheader("Lyrics")

    lyrics = st.text_area(
        label="",
        placeholder="Paste your lyrics here...",
        height=350,
    )

    studio_review = st.checkbox(
        "🎥 Studio Review (Recommended)",
        value=False,
    )

    generate = st.button(
        "🎬 Generate Storyboard",
        use_container_width=True,
    )

with right:

    st.subheader("Project")

    st.info(
        f"""
### Status

🟢 Ready

---

Studio Review

{"✅ Enabled" if studio_review else "⚪ Disabled"}
"""
    )

# --------------------------------------------------
# Generate
# --------------------------------------------------

project = None

if generate:

    if not lyrics.strip():

        st.warning("Please enter lyrics.")

    else:

        try:

            studio = LumixaStudio(
                GEMINI_API_KEY
            )

            st.subheader("Diagnostics")

            st.write("Loaded from:")

            st.code(
                inspect.getfile(
                    LumixaStudio
                )
            )

            st.write("Method Signature")

            st.code(
                str(
                    inspect.signature(
                        studio.create_project
                    )
                )
            )

            project = studio.create_project(
                title="Untitled",
                lyrics=lyrics,
                studio_review=studio_review,
            )

            st.success(
                "Project generated successfully!"
            )

        except Exception as e:

            st.exception(e)

            st.code(
                traceback.format_exc()
            )

# --------------------------------------------------
# Storyboard
# --------------------------------------------------

st.divider()

st.subheader("Storyboard")

container = st.container(border=True)

with container:

    if project is None:

        st.write("No storyboard generated yet.")

    else:

        for scene in project.storyboard.scenes:

            st.markdown("---")

            st.markdown(
                f"## 🎬 Scene {scene.id}"
            )

            st.write(
                f"**Time:** {scene.start}s → {scene.end}s"
            )

            st.write(
                f"**Emotion:** {scene.emotion}"
            )

            st.write(
                scene.description
            )

# --------------------------------------------------

st.divider()

st.caption(
    "Lumixa • From Imagination to Cinema"
)