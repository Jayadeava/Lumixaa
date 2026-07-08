from pathlib import Path

import streamlit as st


def show_logo(width: int = 100):

    project_root = Path(__file__).resolve().parents[3]

    logo = (
        project_root
        / "assets"
        / "logo"
        / "lumixa_logo.svg"
    )

    if logo.exists():

        st.image(
            str(logo),
            width=width,
        )

    else:

        st.warning(
            "Logo not found."
        )