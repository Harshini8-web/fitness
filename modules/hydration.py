# hydration.py
from modules.database import get_connection
from datetime import datetime

def add_water(user_id, water_liters):
    conn = get_connection()
    cur = conn.cursor()

    daily_goal = 3.0  # liters
    percentage = (water_liters / daily_goal) * 100

    if percentage < 80:
        status = 'UnderHydrated'
    elif percentage > 120:
        status = 'OverHydrated'
    else:
        status = 'OnTrack'

    cur.execute("""
        INSERT INTO hydrationlevel (UserID, LogTime, WaterIntake, DailyGoal, PercentageOfGoal, HydrationStatus)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (user_id, datetime.now(), water_liters, daily_goal, percentage, status))

    conn.commit()
    conn.close()
