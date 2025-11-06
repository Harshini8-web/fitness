from modules.database import get_connection
import datetime

def add_workout(username, exercise, duration, calories):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO workouts (username, date, exercise, duration, calories) VALUES (%s, %s, %s, %s, %s)",
        (username, datetime.date.today(), exercise, duration, calories)
    )
    conn.commit()
    conn.close()
