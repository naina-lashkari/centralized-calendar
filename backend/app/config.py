# app/config.py

SECRET_KEY = "super-secret-key-change-this"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

EVENT_DURATION_HOURS = 1

# SQL SERVER CONNECTION
DB_SERVER = "LAPTOP-444"
DB_NAME = "CentralCalendarDB"
DB_DRIVER = "ODBC Driver 17 for SQL Server"

DATABASE_URL = (
    f"DRIVER={{{DB_DRIVER}}};"
    f"SERVER={DB_SERVER};"
    f"DATABASE={DB_NAME};"
    f"Trusted_Connection=yes;"
)
