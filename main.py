from database import connect_db

connection = connect_db()

if connection:
    print("Database connection successful!")
else:
    print("Database connection failed!")