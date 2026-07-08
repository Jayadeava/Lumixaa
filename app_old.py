import streamlit as st
from pathlib import Path

from src.config.settings import GEMINI_API_KEY
from src.core.director import Director

st.set_page_config(
    page_title="Lumixaa",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Lumixaa Studio")

lyrics = st.text_area(
    "Lyrics",
    height=350
)

if st.button("Generate Storyboard"):

    if lyrics.strip():

        with st.spinner("Directing your movie..."):

            director = Director(GEMINI_API_KEY)

            storyboard = director.generate_storyboard(lyrics)

            director.save_storyboard(storyboard)

        st.success("Storyboard generated!")

        st.json(storyboard.model_dump())

    else:

        st.warning("Please enter lyrics.")