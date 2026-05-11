import mysql.connector
from mysql.connector import Error
import time

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "8888",
    "database": "oders"
}

def get_db_connection():
    """Return a live DB connection."""
    return mysql.connector.connect(**DB_CONFIG)
