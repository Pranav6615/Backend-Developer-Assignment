# app/config.py

import os
from dotenv import load_dotenv
from urllib.parse import quote_plus  # Import this tool

# Load environment variables
load_dotenv()

class Config:
    """Base configuration settings."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev_key'
    
    # 1. Get values from .env
    db_user = os.environ.get('DB_USER')
    db_password = os.environ.get('DB_PASSWORD')
    db_host = os.environ.get('DB_HOST')
    db_port = os.environ.get('DB_PORT')
    db_name = os.environ.get('DB_NAME')

    # 2. Print them to the console to DEBUG (Check your terminal when you run this!)
    print(f"--- DEBUG: Loading Config ---")
    print(f"User: {db_user}")
    print(f"Host: {db_host}")
    print(f"Port: {db_port}")
    # Don't print the full password, just check if it exists
    print(f"Password Loaded? {'Yes' if db_password else 'No'}") 

    # 3. Securely encode the password and user
    # This fixes issues where special characters confuse the connection string
    encoded_user = quote_plus(db_user) if db_user else 'root'
    encoded_password = quote_plus(db_password) if db_password else ''

    # 4. Construct the Connection URI
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{encoded_user}:{encoded_password}@{db_host}:{db_port}/{db_name}"
    )
    
    # Print the FINAL URI (Masking password for safety in logs)
    # This helps us see if the string format is correct
    print(f"Connection URI: mysql+pymysql://{encoded_user}:****@{db_host}:{db_port}/{db_name}")
    print(f"-----------------------------")

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('SECRET_KEY')