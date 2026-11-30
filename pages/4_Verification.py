import streamlit as st

from axes.axis_4.view import render
from src.ui import common_population

st.set_page_config(page_title="Trust and verification", layout="wide")
render(common_population())
