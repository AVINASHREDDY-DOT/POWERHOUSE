import streamlit as st
import pandas as pd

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
trains_data = [
    {"train_id": "T101", "type": "Passenger", "priority": 3, "location": "CST", "eta": "12:05", "delay": 5},
    {"train_id": "T102", "type": "Freight",   "priority": 1, "location": "Dadar", "eta": "12:07", "delay": 7},
    {"train_id": "T103", "type": "Express",   "priority": 4, "location": "Kurla", "eta": "12:06", "delay": 2},
]

df = pd.DataFrame(trains_data)

# --- Dashboard ---
st.title("🚆 Railway Traffic Control – V1 (Basic Setup)")
st.subheader("📋 Train Data")
st.dataframe(df)
