import streamlit as st
import pandas as pd
import os

st.title("📑 Reports - Decision Log")

# For demo, just show same data as a "log"
if os.path.exists("trains.csv"):
    df = pd.read_csv("trains.csv")
    st.write("### Decision Log (Demo Data)")
    st.dataframe(df)
else:
    st.error("No log file found.")