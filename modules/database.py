import mysql.connector

# Your MySQL configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",         # change if you have a different MySQL user
    "password": "Harshu200412@",         # put your MySQL password if any
    "database": "fitness_tracker2"
}

def get_connection():
    """Establish MySQL connection."""
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    """Check database connection."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES;")
        print("✅ Database connected successfully!")
        conn.close()
    except Exception as e:
        print("❌ Database connection error:", e)
