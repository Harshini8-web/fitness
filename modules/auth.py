import jwt
import datetime
import hashlib
from modules.database import get_connection

SECRET_KEY = "supersecretkey"

# Hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Verify password
def check_password(input_password, stored_hash):
    return hash_password(input_password) == stored_hash

# Register user
def register_user(username, password):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM User WHERE Name=%s", (username,))
    existing = cursor.fetchone()

    if existing:
        conn.close()
        return False

    # Insert new user
    hashed_pw = hash_password(password)
    cursor.execute("""
        INSERT INTO User (Name, Email, Password, Gender, DateOfBirth, JoinDate)
        VALUES (%s, %s, %s, 'Other', '2000-01-01', CURDATE())
    """, (username, f"{username}@example.com", hashed_pw))
    conn.commit()
    conn.close()
    return True

# Login user
def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM User WHERE Name=%s", (username,))
    user = cursor.fetchone()
    conn.close()

    if user and check_password(password, user["Password"]):
        payload = {
            "user_id": user["UserID"],
            "username": user["Name"],
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        return token
    else:
        return None
