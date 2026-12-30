import mysql.connector
from mysql.connector import Error


def _get_connection():
    """Create a database connection for each write operation."""
    try:
        return mysql.connector.connect(
            host="localhost",
            user="vscode_user",
            password="MySql@12345",
            database="sql_practice"
        )
    except Error as e:
        raise RuntimeError(f"Could not connect to MySQL: {e}") from e


def writeDataShow(show_id, MvName, date, time):
    connection = _get_connection()
    try:
        cursor = connection.cursor()
        query = "INSERT INTO shows VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (show_id, MvName, date, time))
        connection.commit()
        cursor.close()
    except Error as e:
        connection.rollback()
        raise RuntimeError(f"Could not add show: {e}") from e
    finally:
        connection.close()


def writeDataBooking(BookingId, ShowId, CustomerName, Seats, Amount):
    connection = _get_connection()
    try:
        cursor = connection.cursor()
        query = "INSERT INTO bookings VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(
            query,
            (BookingId, ShowId, CustomerName, Seats, Amount)
        )
        connection.commit()
        cursor.close()
    except Error as e:
        connection.rollback()
        raise RuntimeError(f"Could not save booking: {e}") from e
    finally:
        connection.close()


def cancelTicket(BookingId, Amount, Seat):
    connection = _get_connection()
    try:
        cursor = connection.cursor()
        query = """
            UPDATE bookings
            SET Seats = %s, Amount = %s
            WHERE BookingId = %s AND Seats = %s
        """
        cursor.execute(query, ("CANCELLED", Amount, BookingId, Seat))
        connection.commit()
        cursor.close()
    except Error as e:
        connection.rollback()
        raise RuntimeError(f"Could not cancel ticket: {e}") from e
    finally:
        connection.close()
