import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg2.connect(
        dbname="emergency_db",
        user="postgres",
        password="rawatji123",
        host="192.168.1.13", # Hardcode here to test
        port="5432"
    )