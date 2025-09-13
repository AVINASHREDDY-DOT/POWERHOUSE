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
        {"train_id": "T101", "priority": 3, "section_start": "CST", "section_end": "Dadar", "progress": 0.1},
        {"train_id": "T102", "priority": 1, "section_start": "Dadar", "section_end": "Kurla", "progress": 0.4},
        {"train_id": "T103", "priority": 4, "section_start": "Kurla", "section_end": "Ghatkopar", "progress": 0.2},
    ]
    st.session_state.df = pd.DataFrame(trains_data)

df = st.session_state.df.copy()

# --- Simulate train movement ---
df["progress"] += np.random.uniform(0.05, 0.2, size=len(df))
df["progress"] = df["progress"].apply(lambda x: x if x <= 1 else x - 1)

st.title("🚆 Railway Traffic Control – V2 (Simulation)")
st.subheader("📈 Train Movement Progress")
st.dataframe(df)
