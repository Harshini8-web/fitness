from modules.database import get_connection
import datetime

def add_sleep(username, hours):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO sleep (username, date, hours) VALUES (%s, %s, %s)",
        (username, datetime.date.today(), hours)
    )
    conn.commit()
    conn.close()
