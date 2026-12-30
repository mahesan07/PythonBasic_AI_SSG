import streamlit as st
import data_read
import data_write


class TicketCancel:
    def __init__(self):
        self.dataBooking = data_read.getDataBooking()
        self.dataShow = data_read.getDataShow()

    def cancel_booking(self):
        active_bookings = [
            row for row in self.dataBooking
            if row[3] != "CANCELLED"
        ]

        if not active_bookings:
            st.info("There are no active bookings to cancel.")
            return

        booking_ids = list(dict.fromkeys(row[0] for row in active_bookings))

        booking_id = st.selectbox(
            "Select Booking ID:",
            booking_ids,
            index=None,
            placeholder="Choose a booking...",
            key="cancel_booking_id"
        )

        if booking_id is None:
            st.info("Select a booking ID to view its seats.")
            return

        selected_booking = [
            row for row in active_bookings if row[0] == booking_id
        ]

        customer_name = selected_booking[0][2]
        show_id = selected_booking[0][1]
        show_name = next(
            (show[1] for show in self.dataShow if show[0] == show_id),
            "Unknown show"
        )

        st.write("**Customer:**", customer_name)
        st.write("**Movie:**", show_name)

        seat_options = [row[3] for row in selected_booking]
        seats_to_cancel = st.multiselect(
            "Select the seats you want to cancel:",
            seat_options,
            key=f"cancel_seats_{booking_id}"
        )

        if not seats_to_cancel:
            st.info("Choose at least one seat to cancel.")
            return

        refund_total = 0.0
        for row in selected_booking:
            if row[3] in seats_to_cancel:
                refund_total += float(row[4]) * 0.80

        st.write("**Selected seats:**", ", ".join(seats_to_cancel))
        st.write(f"**Estimated refund (80%):** ₹{refund_total:.2f}")

        if st.button("Confirm Cancellation", type="primary"):
            try:
                for row in selected_booking:
                    if row[3] in seats_to_cancel:
                        amount = float(row[4])
                        remaining_amount = round(amount * 0.20, 2)
                        data_write.cancelTicket(
                            booking_id,
                            remaining_amount,
                            row[3]
                        )

                st.success(
                    f"Cancellation successful. Refund amount: ₹{refund_total:.2f}"
                )
                st.rerun()

            except Exception as e:
                st.error(f"Cancellation failed: {e}")
