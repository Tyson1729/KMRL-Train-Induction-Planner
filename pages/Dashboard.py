import streamlit as st
import pandas as pd

st.title("🏠 Dashboard - Fleet Overview")

# Load data
df = pd.read_csv("trains.csv")

# Display train cards
for _, row in df.iterrows():
    with st.container():
        st.markdown(f"### 🚆 {row['Train_ID']}")
        st.write(f"**Fitness Certificate Valid Till:** {row['Fitness_Certificate_Valid']}")
        st.write(f"**JobCard Status:** {row['JobCard_Status']}")
        st.write(f"**Branding Hours Left:** {row['Branding_Hours_Left']} hrs")
        st.write(f"**Mileage:** {row['Mileage_km']} km")
        st.write(f"**Cleaning Status:** {row['Cleaning_Status']}")
        st.write(f"**Status:** {row['Status']}")
        st.divider()

# Summary
st.subheader("📊 Summary")
st.write(df['Status'].value_counts())