import hashlib
import jwt
import streamlit as st

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def check_password(password, hashed):
    return hash_password(password) == hashed

def get_logged_in_user():
    if "token" in st.session_state:
        try:
            decoded = jwt.decode(st.session_state["token"], "mysecretkey", algorithms=["HS256"])
            return decoded["username"]
        except Exception:
            return None
    return None
