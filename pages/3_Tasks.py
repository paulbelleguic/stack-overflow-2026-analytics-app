import streamlit as st

st.set_page_config(page_title="Axis 3 — AI tasks", layout="wide")

from axes.axis_3.view import render
from src.ui import common_population

population = common_population()
render(population)

st.divider()
st.caption("Voluntary survey responses are not representative of all French developers or public-sector staff. Source: Stack Overflow Developer Survey 2026; ODbL 1.0.")
