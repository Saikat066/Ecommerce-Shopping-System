import mysql.connector
from config import DB_CONFIG


def connect_db():
    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"]
        )

        if connection.is_connected():
            print("MySQL Connected Successfully")

        return connection

    except mysql.connector.Error as err:
        print("Database Error:", err)
        return None