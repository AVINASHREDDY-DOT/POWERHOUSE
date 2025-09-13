import streamlit as st
import pandas as pd
import numpy as np

# --- Define Stations and Tracks ---
stations = {
    "CST": [18.9402, 72.8356],
    "Dadar": [19.0184, 72.8425],
    "Kurla": [19.0707, 72.8826],
    "Ghatkopar": [19.0790, 72.9080],
}
tracks = [
    ("CST", "Dadar"),
    ("Dadar", "Kurla"),
    ("Kurla", "Ghatkopar"),
]

# --- Initialize train data ---
if "df" not in st.session_state:
    trains_data = [
        {"train_id": "T101", "priority": 3, "section_start": "CST", "section_end": "Dadar", "progress": 0.9},
        {"train_id": "T102", "priority": 1, "section_start": "CST", "section_end": "Dadar", "progress": 0.8},
        {"train_id": "T103", "priority": 4, "section_start": "Kurla", "section_end": "Ghatkopar", "progress": 0.3},
    ]
    st.session_state.df = pd.DataFrame(trains_data)

df = st.session_state.df.copy()

# --- Detect conflicts ---
conflicts = []
for section, group in df.groupby("section_start"):
    if len(group) > 1:
        conflicts.append((section, group["train_id"].tolist()))

st.title("🚆 Railway Traffic Control – V3 (Conflict Detection)")
st.subheader("⚠ Conflict Alerts")

if conflicts:
    for sec, trains in conflicts:
        st.error(f"Conflict at {sec}: Trains {', '.join(trains)}")
else:
    st.success("✅ No conflicts detected")

st.dataframe(df)
