"""Habit Boxes 2027: a visual habit tracker, served with Streamlit.

The tracker itself is habit_boxes.html. It runs in each visitor's browser and
saves there, so visitors never see each other's habits and the server stores
nothing.
"""
from pathlib import Path

import streamlit as st

PAGE = Path(__file__).parent / "habit_boxes.html"

st.set_page_config(
    page_title="Habit Boxes 2027",
    page_icon=":material/grid_view:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Let the tracker fill the whole window instead of sitting in Streamlit's page.
st.html(
    """
    <style>
      header[data-testid="stHeader"], footer { display: none; }
      .stApp { overflow: hidden; background: #251a2b; }
      .stApp iframe {
        position: fixed; inset: 0; width: 100vw !important;
        height: 100vh !important; height: 100dvh !important;
        border: 0; z-index: 10;
      }
    </style>
    """
)

st.iframe(PAGE, height=900, alt="Habit Boxes 2027 tracker")
