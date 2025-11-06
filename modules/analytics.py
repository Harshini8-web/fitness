import pandas as pd
from modules.database import get_connection

def get_summary(username):
    conn = get_connection()

    workouts = pd.read_sql(f"SELECT * FROM workouts WHERE username='{username}'", conn)
    diet = pd.read_sql(f"SELECT * FROM diet WHERE username='{username}'", conn)
    hydration = pd.read_sql(f"SELECT * FROM hydration WHERE username='{username}'", conn)
    sleep = pd.read_sql(f"SELECT * FROM sleep WHERE username='{username}'", conn)

    summary = {
        "total_workouts": len(workouts),
        "total_calories_burned": workouts["calories"].sum() if not workouts.empty else 0,
        "total_calories_intake": diet["calories"].sum() if not diet.empty else 0,
        "total_water": hydration["water_ml"].sum() if not hydration.empty else 0,
        "avg_sleep": round(sleep["hours"].mean(), 1) if not sleep.empty else 0
    }

    conn.close()
    return summary
