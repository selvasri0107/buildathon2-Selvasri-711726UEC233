"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""

import streamlit as st
import pandas as pd

# ---------- 1. Page Setup ----------
st.set_page_config(
    page_title="WattWatch",
    page_icon="⚡",
    layout="wide"
)

# ---------- 2. Memory ----------
if "entries" not in st.session_state:
    st.session_state.entries = []

# ---------- 3. Sidebar ----------
with st.sidebar:
    st.header("About WattWatch")
    st.write("A Smart Electricity Monitoring and Management App.")
    st.write("Developed by: Selvasri S")

# ---------- 4. Title ----------
st.title("⚡ WattWatch")
st.caption("Smart Electricity Monitoring and Management")

# ---------- 5. Inputs ----------
st.subheader("Add Electrical Appliance")

device_name = st.text_input("Enter Device Name")

power = st.number_input(
    "Power Consumption (Watts)",
    min_value=0.0,
    step=1.0
)

hours = st.number_input(
    "Daily Usage (Hours)",
    min_value=0.0,
    max_value=24.0,
    step=0.5
)

# ---------- 6. Action + Logic ----------
if st.button("Add Appliance"):
    if device_name.strip() and power > 0 and hours > 0:

        daily_energy = (power * hours) / 1000
        monthly_energy = daily_energy * 30

        st.session_state.entries.append({
            "Device": device_name,
            "Power (W)": power,
            "Hours": hours,
            "Daily Units": daily_energy,
            "Monthly Units": monthly_energy
        })

        st.success(f"{device_name} added successfully!")

    else:
        st.warning("Please enter valid appliance details.")

# ---------- 7. Output ----------
st.subheader("Electricity Consumption Report")

if st.session_state.entries:

    total_energy = sum(
        item["Daily Units"]
        for item in st.session_state.entries
    )

    total_monthly = sum(
        item["Monthly Units"]
        for item in st.session_state.entries
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Daily Consumption",
        f"{total_energy:.3f} kWh"
    )

    col2.metric(
        "Monthly Consumption",
        f"{total_monthly:.3f} kWh"
    )

    # Display appliance details
    st.subheader("Appliance Details")

    st.dataframe(
        pd.DataFrame(st.session_state.entries),
        use_container_width=True
    )

    # Prepare chart data as rows
    chart_data = pd.DataFrame([
        {
            "Device Name": item["Device"],
            "Daily Consumption (kWh)": item["Daily Units"]
        }
        for item in st.session_state.entries
    ])

    # Display chart
    st.subheader("Appliance-wise Energy Usage")

    st.bar_chart(
        chart_data,
        x="Device Name",
        y="Daily Consumption (kWh)"
    )

else:
    st.info("No appliances added yet. Start by adding an appliance!")
