import os
from datetime import timedelta

# =======================
# JWT CONFIGURATION
# =======================
SECRET_KEY = os.getenv("SECRET_KEY", "MY_SECRET_KEY_123")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


# =======================
# DATABASE CONFIGURATION
# =======================
DB_DRIVER = "ODBC Driver 17 for SQL Server"
DB_SERVER = "LAPTOP-444"
DB_NAME = "CentralCalendarDB"
DB_TRUSTED = "yes"

# SQLALCHEMY URI (optional future use)
DATABASE_URL = f"mssql+pyodbc://@{DB_SERVER}/{DB_NAME}?trusted_connection={DB_TRUSTED}&driver={DB_DRIVER}"

# =======================
# EVENT DEFAULT TIME
# =======================
EVENT_DURATION_HOURS = 1
