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

        print("Database connected")

        return connection

    except mysql.connector.Error as err:

        print("Database Error:", err)

        return None


def execute_query(query, values=None):

    connection = connect_db()

    if connection is None:
        return None

    cursor = connection.cursor(dictionary=True)

    try:

        if values:
            cursor.execute(query, values)
        else:
            cursor.execute(query)

        # SELECT query
        if query.strip().upper().startswith("SELECT"):

            results = cursor.fetchall()

            print("Fetched Data:", results)

            return results

        # INSERT / UPDATE / DELETE
        connection.commit()

        return True

    except Exception as e:

        print("Query Error:", e)

        return None

    finally:

        cursor.close()
        connection.close()