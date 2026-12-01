import streamlit as st

from axes.axis_4.view import render
from src.ui import common_population

st.set_page_config(page_title="Axis 4 — Trust and verification", layout="wide")
render(common_population())
