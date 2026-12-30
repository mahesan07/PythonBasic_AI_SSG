import streamlit as st

import data_read
import data_write


class Ticket:
    def __init__(self):
        self.dataBooking = data_read.getDataBooking()
        self.dataShows = data_read.getDataShow()

    def reset_movie_selection(self):
        st.session_state["booking_show"] = None
        st.session_state["selected_seats"] = []
        st.session_state["active_show"] = None
        st.session_state["customer_name"] = ""

    def reset_show_selection(self):
        st.session_state["selected_seats"] = []
        st.session_state["active_show"] = None

    def toggle_seat(self, seat):
        if seat in st.session_state.selected_seats:
            st.session_state.selected_seats.remove(seat)
        else:
            st.session_state.selected_seats.append(seat)

    def book_tickets(self):
        if "selected_seats" not in st.session_state:
            st.session_state.selected_seats = []
        if "active_show" not in st.session_state:
            st.session_state.active_show = None

        if not self.dataShows:
            st.warning("No shows available.")
            return

        st.subheader("1. Select Movie")
        movies = list(set(dict.fromkeys(row[1] for row in self.dataShows)))

        MvName = st.selectbox(
            "Select a Movie:",
            movies,
            index=None,
            placeholder="Choose a movie...",
            key="booking_movie",
            on_change=self.reset_movie_selection
        )

        if MvName is None:
            st.info("Please select a movie to continue.")
            return

        st.subheader("2. Select Show")
        available_shows = [
            row for row in self.dataShows
            if row[1].strip().lower() == MvName.strip().lower()
        ]

        selected_show_row = st.selectbox(
            "Available Shows:",
            available_shows,
            index=None,
            format_func=lambda row: f"{row[0]} | {row[2]} | {row[3]}",
            placeholder="Choose a show...",
            key="booking_show",
            on_change=self.reset_show_selection
        )

        if selected_show_row is None:
            st.info("Please select a show to continue.")
            return

        selected_show = selected_show_row[0]
        if st.session_state.active_show != selected_show:
            st.session_state.active_show = selected_show
            st.session_state.selected_seats = []

        st.subheader("3. Customer Details")
        customer_name = st.text_input(
            "Enter customer name:",
            key="customer_name"
        )

        if not customer_name.strip():
            st.info("Enter customer details to continue.")
            return

        # Read again so seats booked by another user are not shown as available.
        self.dataBooking = data_read.getDataBooking()
        booked_seats = [
            row[3] for row in self.dataBooking
            if row[1] == selected_show and row[3] != "CANCELLED"
        ]

        st.subheader("4. Select Your Seats")
        st.markdown("### 🎬 SCREEN")

        header_cols = st.columns(8)
        for j in range(8):
            header_cols[j].markdown(f"**{j + 1}**")

        for i in range(5):
            row_letter = chr(i + 65)
            cols = st.columns(8)

            for j in range(8):
                seat = row_letter + str(j + 1)
                with cols[j]:
                    if seat in booked_seats:
                        st.button(
                            "❌",
                            key=f"seat_{selected_show}_{seat}",
                            disabled=True
                        )
                    else:
                        symbol = (
                            "🟢" if seat in st.session_state.selected_seats
                            else "⬜"
                        )
                        st.button(
                            symbol,
                            key=f"seat_{selected_show}_{seat}",
                            on_click=self.toggle_seat,
                            args=(seat,)
                        )

        st.caption("⬜ Available    🟢 Selected    ❌ Booked")

        customer_booking = list(st.session_state.selected_seats)
        if not customer_booking:
            st.info("Select at least one seat to see the booking summary.")
            return

        st.subheader("5. Booking Summary")
        st.write("**Customer:**", customer_name)
        st.write("**Selected Seats:**", ", ".join(customer_booking))

        seat_amount = {}
        for seat in customer_booking:
            if seat[0] in "AB":
                seat_amount[seat] = 150
            elif seat[0] in "CD":
                seat_amount[seat] = 200
            else:
                seat_amount[seat] = 250

        total = sum(seat_amount.values())
        st.write(f"**Total Amount:** ₹{total}")

        if st.button("Confirm Booking", type="primary"):
            try:
                # Refresh immediately before saving to catch seats booked since page load.
                latest_bookings = data_read.getDataBooking()
                latest_booked_seats = {
                    row[3] for row in latest_bookings
                    if row[1] == selected_show and row[3] != "CANCELLED"
                }

                unavailable = [
                    seat for seat in customer_booking
                    if seat in latest_booked_seats
                ]
                if unavailable:
                    st.error(
                        "These seats have just been booked: " +
                        ", ".join(unavailable) + ". Please select again."
                    )
                    st.session_state.selected_seats = []
                    st.rerun()

                booking_count = 0
                for row in latest_bookings:
                    try:
                        booking_count = max(
                            booking_count, int(str(row[0])[2:])
                        )
                    except (ValueError, TypeError):
                        continue

                booking_id = "BK" + str(booking_count + 1).zfill(4)

                for seat in customer_booking:
                    data_write.writeDataBooking(
                        booking_id,
                        selected_show,
                        customer_name.strip(),
                        seat,
                        seat_amount[seat]
                    )

                st.success("Booking Successful!")
                st.write("**Booking ID:**", booking_id)
                st.write("**Customer:**", customer_name.strip())
                st.write("**Seats:**", ", ".join(customer_booking))
                st.write(f"**Amount Paid:** ₹{total}")

                st.session_state.selected_seats = []
                self.dataBooking = data_read.getDataBooking()
                st.rerun()

            except Exception as e:
                st.error(f"Booking failed: {e}")
