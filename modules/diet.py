from modules.database import get_connection
import datetime

def add_meal(username, meal, calories):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO diet (username, date, meal, calories) VALUES (%s, %s, %s, %s)",
        (username, datetime.date.today(), meal, calories)
    )
    conn.commit()
    conn.close()
