import mysql.connector

def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Vi_ya123",
        database="hospital_db"
    )
    return connection
