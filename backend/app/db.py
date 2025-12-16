import pyodbc
from app.config import DB_DRIVER, DB_SERVER, DB_NAME, DB_TRUSTED

def get_connection():
    conn = pyodbc.connect(
        f"DRIVER={{{DB_DRIVER}}};"
        f"SERVER={DB_SERVER};"
        f"DATABASE={DB_NAME};"
        f"Trusted_Connection={DB_TRUSTED};"
    )
    return conn
