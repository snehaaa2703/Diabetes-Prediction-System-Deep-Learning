import mysql.connector

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="YOUR_USERNAME",  # Change to your MySQL username
        password="YOUR_PASSWORD",  # Change to your MySQL password
        database="diabetes_prediction"
    )
    return connection