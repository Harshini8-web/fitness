import streamlit as st
import mysql.connector
import pandas as pd
from datetime import date, datetime

# ---------- DATABASE CONNECTION ----------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Harshu200412@",  # 🔹 Replace with your MySQL password
        database="fitness_tracker2"
    )
# app.py
import streamlit as st

st.set_page_config(page_title="Fitness Tracker", layout="wide")

st.title("🏠 Welcome to the Fitness Tracker")
st.write("""
Track your fitness goals, hydration, and more — all in one place.  
Use the sidebar to navigate between different pages.
""")

# ---------- AUTH FUNCTIONS ----------
def create_users_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            UserID INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(100) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def register_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        conn.commit()
        conn.close()
        return True
    except mysql.connector.IntegrityError:
        return False

def login_user(username, password):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    user = cur.fetchone()
    conn.close()
    return user

# ---------- PAGE SETUP ----------
st.set_page_config(page_title="🏋️ Fitness Tracker", layout="wide")
create_users_table()

st.sidebar.title("🔐 Authentication")

# ---------- LOGIN / REGISTER ----------
if "user" not in st.session_state:
    choice = st.sidebar.radio("Choose an option:", ["Login", "Register"])

    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")

    if choice == "Register":
        if st.sidebar.button("Register"):
            if register_user(username, password):
                st.sidebar.success("✅ Registered successfully! Please login.")
            else:
                st.sidebar.error("⚠️ Username already exists.")
    else:
        if st.sidebar.button("Login"):
            user = login_user(username, password)
            if user:
                st.session_state["user"] = user
                st.rerun()
            else:
                st.sidebar.error("❌ Invalid credentials. Please try again.")

else:
    user = st.session_state["user"]
    username = user["username"]
    user_id = user["UserID"]

    st.sidebar.success(f"👋 Welcome, {username}")
    if st.sidebar.button("Logout"):
        st.session_state.pop("user")
        st.rerun()

    # ---------- MAIN DASHBOARD ----------
    st.title("🏋️‍♀️ Fitness Tracking Dashboard")
    page = st.sidebar.radio(
        "Navigate to:",
        ["🏠 Home", "🏋️ Workout Log", "🍎 Diet Log", "😴 Sleep Log", "💧 Hydration Log"]
    )

    # ---------- HOME ----------
    if page == "🏠 Home":
        st.subheader("📊 Welcome to your Fitness Tracker")
        st.write("""
        Track your **workouts**, **meals**, **sleep**, and **hydration** all in one place.  
        Use the sidebar to switch between sections.
        """)

    # ---------- WORKOUT LOG ----------
    elif page == "🏋️ Workout Log":
        st.header("🏋️ Workout Tracker")

        # Create table if not exists
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS WorkoutLog (
                WorkoutID INT AUTO_INCREMENT PRIMARY KEY,
                UserID INT,
                Date DATE,
                Exercise VARCHAR(100),
                Duration INT,
                CaloriesBurned FLOAT,
                FOREIGN KEY (UserID) REFERENCES users(UserID)
            )
        """)
        conn.commit()
        conn.close()

        exercise = st.text_input("Exercise Name")
        duration = st.number_input("Duration (minutes)", 1, 300, 30)
        calories = st.number_input("Calories Burned", 0.0, 2000.0, 100.0)
        wdate = st.date_input("Date", date.today())

        if st.button("Add Workout"):
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO WorkoutLog (UserID, Date, Exercise, Duration, CaloriesBurned)
                VALUES (%s, %s, %s, %s, %s)
            """, (user_id, wdate, exercise, duration, calories))
            conn.commit()
            conn.close()
            st.success(f"✅ Added {exercise} ({duration} min, {calories} cal)")

        conn = get_connection()
        df = pd.read_sql(f"SELECT Date, Exercise, Duration, CaloriesBurned FROM WorkoutLog WHERE UserID={user_id}", conn)
        conn.close()
        st.dataframe(df)

    # ---------- DIET LOG ----------
    elif page == "🍎 Diet Log":
        st.header("🍎 Diet Tracker")

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS DietLog (
                DietID INT AUTO_INCREMENT PRIMARY KEY,
                UserID INT,
                Date DATE,
                MealType VARCHAR(50),
                Calories FLOAT,
                Protein FLOAT,
                Carbs FLOAT,
                Fat FLOAT,
                FOREIGN KEY (UserID) REFERENCES users(UserID)
            )
        """)
        conn.commit()
        conn.close()

        meal = st.selectbox("Meal Type", ["Breakfast", "Lunch", "Dinner", "Snack"])
        calories = st.number_input("Calories", 0.0, 2000.0, 250.0)
        protein = st.number_input("Protein (g)", 0.0, 200.0, 10.0)
        carbs = st.number_input("Carbs (g)", 0.0, 300.0, 20.0)
        fat = st.number_input("Fat (g)", 0.0, 100.0, 5.0)
        ddate = st.date_input("Date", date.today())

        if st.button("Add Meal"):
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO DietLog (UserID, Date, MealType, Calories, Protein, Carbs, Fat)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (user_id, ddate, meal, calories, protein, carbs, fat))
            conn.commit()
            conn.close()
            st.success(f"✅ {meal} logged successfully!")

        conn = get_connection()
        df = pd.read_sql(f"SELECT Date, MealType, Calories, Protein, Carbs, Fat FROM DietLog WHERE UserID={user_id}", conn)
        conn.close()
        st.dataframe(df)

    # ---------- SLEEP LOG ----------
    elif page == "😴 Sleep Log":
        st.header("😴 Sleep Tracker")

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS SleepLog (
                SleepID INT AUTO_INCREMENT PRIMARY KEY,
                UserID INT,
                Date DATE,
                HoursSlept FLOAT,
                SleepQuality VARCHAR(50),
                FOREIGN KEY (UserID) REFERENCES users(UserID)
            )
        """)
        conn.commit()
        conn.close()

        hours = st.number_input("Hours Slept", 0.0, 24.0, 7.0)
        sdate = st.date_input("Date", date.today())

        if st.button("Add Sleep Entry"):
            if hours < 6:
                quality = "Poor"
            elif 6 <= hours <= 8:
                quality = "Good"
            else:
                quality = "Excellent"

            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO SleepLog (UserID, Date, HoursSlept, SleepQuality)
                VALUES (%s, %s, %s, %s)
            """, (user_id, sdate, hours, quality))
            conn.commit()
            conn.close()
            st.success(f"✅ Sleep logged: {hours}h ({quality})")

        conn = get_connection()
        df = pd.read_sql(f"SELECT Date, HoursSlept, SleepQuality FROM SleepLog WHERE UserID={user_id}", conn)
        conn.close()
        st.dataframe(df)
    # ---------- HYDRATION LOG ----------
    st.title("💧 Hydration Tracker")
from modules.hydration import add_water
# --- Input section ---
user_id = st.number_input("Enter your User ID", min_value=1, step=1)
water_intake = st.number_input("Enter Water Intake (liters)", min_value=0.0, step=0.1)

if st.button("Log Water Intake"):
    try:
        add_water(user_id, water_intake)
        st.success("✅ Water intake logged successfully!")
    except Exception as e:
        st.error(f"❌ Error logging intake: {e}")

# --- Display history ---
if user_id:
    try:
        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT HydrationID, LogTime, WaterIntake, DailyGoal, PercentageOfGoal, HydrationStatus
            FROM hydrationlevel
            WHERE UserID = %s
            ORDER BY LogTime DESC
        """, (user_id,))
        data = cur.fetchall()
        conn.close()

        if data:
            df = pd.DataFrame(data)
            st.subheader("📋 Your Hydration History")
            st.dataframe(df, use_container_width=True)

            # Show goal progress
            latest = df.iloc[0]
            st.subheader("💦 Today's Progress")
            st.progress(min(latest["PercentageOfGoal"] / 100, 1.0))
            st.write(f"**{latest['PercentageOfGoal']:.2f}%** of your daily goal achieved!")

        else:
            st.info("No hydration logs yet. Start by adding your first record!")
    except Exception as e:
        st.error(f"❌ Database error: {e}")