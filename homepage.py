import streamlit as st

st.set_page_config(page_title="Kochi Metro - Fleet Planning", layout="wide")

st.title("🚇 Kochi Metro Fleet Decision-Support Demo")

st.markdown("""Welcome to the **Kochi Metro Fleet Planning Demo App**!  

This tool helps operations staff make nightly decisions about which trains should:
- ✅ Enter Service
- ⏳ Stay on Standby
- 🔧 Go for Maintenance

**Pages:**
- **🏠 Dashboard** → View all train details and summary  
- **🛠️ Planning** → Get auto-suggested induction list with filters  
- **📊 Simulation** → Upload a custom CSV and see results  
- **📑 Reports** → View logs and historical decisions  

Use the sidebar to navigate through the pages.""")