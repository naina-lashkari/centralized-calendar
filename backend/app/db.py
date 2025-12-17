# app/db.py

import pyodbc
from app.config import DATABASE_URL

def get_connection():
    return pyodbc.connect(DATABASE_URL)
