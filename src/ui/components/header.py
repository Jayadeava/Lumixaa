import streamlit as st

from .logo import show_logo


def show_header():

    col1, col2 = st.columns([1, 5])

    with col1:
        show_logo(95)

    with col2:
        st.markdown(
            """
# Lumixa Studio

**From Imagination to Cinema**
"""
        )

    st.divider()