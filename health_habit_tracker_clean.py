

# File: health_habit_tracker_clean.py

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date as dt

# -----------------------
# Data handling functions
# -----------------------
@st.cache_data
def load_data():
    """Load health data from CSV or create empty DataFrame."""
    try:
        df = pd.read_csv("health_data.csv")
    except FileNotFoundError:
        df = pd.DataFrame(columns=[
            "Date",
            "Sleep_hours",
            "Water_liters",
            "Exercise_minutes",
            "Habits_score",
            "Calories_intake"
        ])
    return df

def save_data(df):
    """Save DataFrame to CSV."""
    df.to_csv("health_data.csv", index=False)

def ai_recommendation(df):
    """Generate AI-style recommendations based on latest entry."""
    recommendations = []
    if not df.empty:
        last_row = df.iloc[-1]
        if last_row['Sleep_hours'] < 6:
            recommendations.append("😴 Sleep at least 7-8 hours tonight.")
        if last_row['Water_liters'] < 2:
            recommendations.append("💧 Drink more water today.")
        if last_row['Exercise_minutes'] < 30:
            recommendations.append("🏃‍♂️ Do at least 30 minutes of exercise.")
        if last_row['Habits_score'] < 5:
            recommendations.append("📌 Focus on building your daily habits.")
        if last_row['Calories_intake'] > 2500:
            recommendations.append("🍽 Watch your calorie intake today.")
    return recommendations

# -----------------------
# Plot trends using Plotly
# -----------------------
def plot_trends(df):
    if df.empty:
        st.info("No data to show trends yet!")
        return

    st.subheader("📈 Health Trends Over Time")

    # Sleep trend
    fig_sleep = px.line(df, x="Date", y="Sleep_hours", title="Sleep Hours", markers=True)
    st.plotly_chart(fig_sleep, use_container_width=True)

    # Water trend
    fig_water = px.line(df, x="Date", y="Water_liters", title="Water Intake (Liters)", markers=True)
    st.plotly_chart(fig_water, use_container_width=True)

    # Exercise trend
    fig_exercise = px.line(df, x="Date", y="Exercise_minutes", title="Exercise Minutes", markers=True)
    st.plotly_chart(fig_exercise, use_container_width=True)

# -----------------------
# Streamlit App UI
# -----------------------
st.set_page_config(page_title="Health & Habit Tracker", layout="wide")
st.title("💪 Personal Health & Habit Tracker with AI Coach")

# Sidebar input
st.sidebar.header("Add Today's Data")
today_date = st.sidebar.date_input("Date", dt.today())
sleep = st.sidebar.number_input("Sleep hours", min_value=0, max_value=24, step=1)
water = st.sidebar.number_input("Water intake (Liters)", min_value=0.0, max_value=10.0, step=0.1)
exercise = st.sidebar.number_input("Exercise minutes", min_value=0, max_value=180, step=5)
habits = st.sidebar.slider("Habits Score (0-10)", 0, 10, 5)
calories = st.sidebar.number_input("Calories Intake", min_value=0, max_value=5000, step=50)

# Load existing data
df = load_data()

# Add new entry
if st.sidebar.button("Add Data"):
    new_data = {
        "Date": today_date.strftime("%Y-%m-%d"),
        "Sleep_hours": sleep,
        "Water_liters": water,
        "Exercise_minutes": exercise,
        "Habits_score": habits,
        "Calories_intake": calories
    }
    df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    save_data(df)
    st.success("✅ Data added successfully!")

# Show trends
plot_trends(df)

# Show AI recommendations
st.subheader("🤖 AI Coach Recommendations")
recommendations = ai_recommendation(df)
if recommendations:
    for rec in recommendations:
        st.info(rec)
else:
    st.info("Add some data to get personalized recommendations!")

# Show logged data
st.subheader("📊 Your Logged Data")
st.dataframe(df)
