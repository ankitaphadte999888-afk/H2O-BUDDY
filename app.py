import streamlit as st
import pandas as pd
import datetime

# -------------------------------
# H2O Buddy - Hydration Tracker
# -------------------------------

st.title("💧 H2O Buddy - Hydration Tracker")

# Sidebar inputs
st.sidebar.header("Log Your Water Intake")

# User sets custom daily goal
goal = st.sidebar.number_input("Set your daily goal (ml):", min_value=500, value=2000, step=100)

# Input: amount of water consumed
amount = st.sidebar.number_input("Enter amount (ml):", min_value=50, step=50)

# Input: time of intake
time = st.sidebar.time_input("Time of intake:", datetime.datetime.now().time())

# Button to add entry
if st.sidebar.button("Add Entry"):
    if "log" not in st.session_state:
        st.session_state["log"] = []
    # Format time as HH:MM (no microseconds)
    formatted_time = time.strftime("%H:%M")
    st.session_state["log"].append({"Amount (ml)": amount, "Time": formatted_time})
    st.success(f"Logged {amount} ml at {formatted_time}")

# Display hydration log
st.subheader("Today's Hydration Log")
if "log" in st.session_state and len(st.session_state["log"]) > 0:
    df = pd.DataFrame(st.session_state["log"])
    st.table(df)

    # Calculate total intake
    total = df["Amount (ml)"].sum()
    st.metric("Total Intake (ml)", total)

    # Progress bar toward custom goal
    progress = min(total / goal, 1.0)
    st.progress(progress)
    if total >= goal:
        st.success("🎉 Goal reached! Stay hydrated!")

    # Convert Time column to datetime (hour:minute only)
    df["Time"] = pd.to_datetime(df["Time"], format="%H:%M", errors="coerce")
    df_sorted = df.sort_values("Time")

    # Line chart of intake trend
    st.subheader("📈 Intake Trend (Line Chart)")
    st.line_chart(df_sorted.set_index("Time")["Amount (ml)"])

    # Bar chart of intake amounts (grouped by time slots)
    st.subheader("📊 Intake Amounts (Bar Chart)")
    df_bar = df_sorted.groupby("Time")["Amount (ml)"].sum()
    st.bar_chart(df_bar)

    # Reminder if last intake was > 2 hours ago
    last_time = pd.to_datetime(df["Time"].iloc[-1])
    now = datetime.datetime.now()
    diff = (now - last_time).seconds / 3600  # hours
    if diff >= 2:
        st.warning("⏰ It's been over 2 hours since your last drink. Time to hydrate!")
else:
    st.info("No entries yet. Log your first intake in the sidebar.")
