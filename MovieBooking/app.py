import streamlit as st

from report import Report
from cancel_booking import TicketCancel
from show_DataWrite import Show
from ticket_booking import Ticket


st.set_page_config(page_title="Movie Ticket Booking", page_icon="🎬", layout="wide")

st.title("🎬 Movie Ticket Booking")
st.subheader("Welcome to our Theatre!")

option = st.selectbox(
    "Select an Option",
    ["Add Shows", "Book Tickets", "Cancel Booking", "Show Report"]
)

st.divider()

try:
    if option == "Add Shows":
        st.header("Add New Shows")
        obj = Show()
        obj.write_data_shows()

    elif option == "Book Tickets":
        obj = Ticket()
        obj.book_tickets()

    elif option == "Cancel Booking":
        st.header("Cancel Booking")
        obj = TicketCancel()
        obj.cancel_booking()

    elif option == "Show Report":
        st.header("Show Report")
        obj = Report()
        obj.show_report()

except Exception as e:
    st.error(f"Something went wrong: {e}")
    st.info("Check that MySQL is running and the database/tables are available.")
