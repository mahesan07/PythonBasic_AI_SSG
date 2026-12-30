import streamlit as st
import data_read


class Report:
    def __init__(self):
        self.dataBooking = data_read.getDataBooking()
        self.dataShows = data_read.getDataShow()

    def show_report(self):
        if not self.dataShows:
            st.info("No shows available.")
            return

        st.subheader("📊 Theatre Report")

        for show in self.dataShows:
            show_id = show[0]
            movie = show[1]

            show_bookings = [
                booking for booking in self.dataBooking
                if booking[1] == show_id
            ]

            active_bookings = [
                booking for booking in show_bookings
                if booking[3] != "CANCELLED"
            ]

            booked_count = len(active_bookings)
            total_seats = 40
            free_seats = total_seats - booked_count
            occupancy = (booked_count / total_seats) * 100
            revenue = sum(float(booking[4]) for booking in show_bookings)

            with st.container(border=True):
                st.subheader(movie)
                st.write(f"**Show ID:** {show_id}")
                st.write(f"**Date:** {show[2]}")
                st.write(f"**Time:** {show[3]}")
                col1, col2, col3 = st.columns(3)
                col1.metric("Booked Seats", booked_count)
                col2.metric("Available Seats", free_seats)
                col3.metric("Occupancy", f"{occupancy:.2f}%")
                st.metric("Revenue (after refunds)", f"₹{revenue:.2f}")
