import datetime
import streamlit as st

import data_read
import data_write


class Show:
    def __init__(self):
        self.data = data_read.getDataShow()

    def write_data_shows(self):
        n = st.number_input(
            "Enter the number of shows:",
            min_value=1,
            value=1,
            step=1,
            key="number_of_shows"
        )

        for j in range(int(n)):
            st.subheader(f"Show {j + 1}")

            MvName = st.text_input(
                "Enter the movie name:",
                key=f"movie_name_{j}"
            )

            date = st.date_input(
                "Enter the date of the movie:",
                min_value=datetime.date.today(),
                value=datetime.date.today(),
                key=f"date_{j}"
            )

            show_time = st.time_input(
                "Enter the timing of the show:",
                key=f"time_{j}"
            ).strftime("%H:%M")

            if st.button("Upload Data", key=f"upload_{j}"):
                if not MvName.strip():
                    st.warning("Please enter the movie name.")
                    continue

                self.data = data_read.getDataShow()
                duplicate = any(
                    str(date) == str(row[2]) and
                    show_time[:5] == str(row[3])[:5]
                    for row in self.data
                )

                if duplicate:
                    st.error("A show already exists at this date and time.")
                    continue

                show_count = 0
                for row in self.data:
                    try:
                        current_id = int(str(row[0])[1:])
                        show_count = max(show_count, current_id)
                    except (ValueError, TypeError):
                        continue

                show_id = "S" + str(show_count + 1)

                try:
                    data_write.writeDataShow(
                        show_id,
                        MvName.strip().lower(),
                        date,
                        show_time
                    )
                    st.success(f"Show added successfully! Show ID: {show_id}")
                    self.data = data_read.getDataShow()
                except Exception as e:
                    st.error(f"Could not add show: {e}")
