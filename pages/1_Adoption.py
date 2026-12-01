"""Axis 1 page entry."""
import streamlit as st

from src.ui import common_population
from axes.axis_1.view import render

st.set_page_config(page_title="AI adoption and profiles", layout="wide")
render(common_population())
