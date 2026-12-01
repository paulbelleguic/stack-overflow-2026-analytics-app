import streamlit as st

from axes.axis_5.view import render
from src.ui import common_population

st.set_page_config(page_title="Axis 5 — Training and support", layout="wide")
render(common_population())
