import streamlit as st
import pandas as pd

st.title("📊 Simulation - What-If Analysis")

uploaded_file = st.file_uploader("Upload a custom train CSV", type=["csv"])
if uploaded_file is not None:
    sim_df = pd.read_csv(uploaded_file)
    st.write("### Simulation Data")
    st.dataframe(sim_df)
    st.write("### Summary of Simulation")
    st.write(sim_df['Status'].value_counts())
else:
    st.info("Upload a CSV file to run a simulation.")