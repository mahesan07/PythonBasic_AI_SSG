import mysql.connector
from mysql.connector import Error


def _get_connection():
    """Create a database connection for each read operation."""
    try:
        return mysql.connector.connect(
            host="localhost",
            user="vscode_user",
            password="MySql@12345",
            database="sql_practice"
        )
    except Error as e:
        raise RuntimeError(f"Could not connect to MySQL: {e}") from e


def getDataShow():
    connection = _get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM shows")
        rows = cursor.fetchall()
        cursor.close()
        return rows
    except Error as e:
        raise RuntimeError(f"Could not read shows: {e}") from e
    finally:
        connection.close()


def getDataBooking():
    connection = _get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM bookings")
        rows = cursor.fetchall()
        cursor.close()
        return rows
    except Error as e:
        raise RuntimeError(f"Could not read bookings: {e}") from e
    finally:
        connection.close()
