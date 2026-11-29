"""Native page entry: shared population, then axis-specific presentation."""
import streamlit as st
st.set_page_config(page_title='Axis 2 — AI Tools', layout='wide')
from src.ui import common_population
from axes.axis_2.view import render
render(common_population())
