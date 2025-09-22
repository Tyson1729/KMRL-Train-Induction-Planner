import streamlit as st
import pandas as pd

st.title("🛠️ Planning - Auto Suggestion")

df = pd.read_csv("trains.csv")

# Simple Auto Suggestion: Filter "Fit" trains and sort by mileage (low first)
suggested = df[df["Status"] == "Fit"].sort_values(by="Mileage_km", ascending=True)

st.subheader("🔮 Auto-Suggested Induction List")
st.dataframe(suggested)

# Filters
st.subheader("🔍 Filters")
status_filter = st.multiselect("Select Status", df['Status'].unique(), default=list(df['Status'].unique()))
cleaning_filter = st.selectbox("Cleaning Status", ["All", "Cleaned", "Pending"])

filtered_df = df[df['Status'].isin(status_filter)]
if cleaning_filter != "All":
    filtered_df = filtered_df[filtered_df["Cleaning_Status"] == cleaning_filter]

st.write("### Filtered Results")
st.dataframe(filtered_df)