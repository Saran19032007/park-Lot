import time
import textwrap
from datetime import datetime

import streamlit as st

from parking import (
    ParkingLot,
    MAX_SLOTS,
    REG_NO_LEN
)


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Parking Lot Management",
    page_icon="🚗",
    layout="wide"
)


# ==========================================================
# SESSION STATE
# ==========================================================

if "parking_lot" not in st.session_state:

    st.session_state.parking_lot = ParkingLot()


parking_lot = st.session_state.parking_lot


# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown(
    """
    <style>

    .main {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
    }

    .title {
        font-size: 38px;
        font-weight: 800;
        color: #111827;
        margin-bottom: 5px;
    }

    .subtitle {
        color: #6b7280;
        margin-bottom: 25px;
    }

    .slot {
        padding: 15px;
        border-radius: 12px;
        min-height: 120px;
        margin-bottom: 15px;
        border: 1px solid #e5e7eb;
    }

    .slot-free {
        background-color: #ecfdf5;
        border-left: 5px solid #16a34a;
    }

    .slot-busy {
        background-color: #eef2ff;
        border-left: 5px solid #4f46e5;
    }

    .slot-number {
        font-size: 13px;
        color: #6b7280;
    }

    .slot-reg {
        font-size: 17px;
        font-weight: 700;
        margin-top: 8px;
    }

    .slot-status {
        font-size: 12px;
        font-weight: 700;
        margin-top: 8px;
    }

    .result-card {
        background-color: #eef2ff;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #c7d2fe;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def format_duration(seconds):

    seconds = int(max(0, seconds))

    hours = seconds // 3600

    minutes = (
        seconds % 3600
    ) // 60

    secs = seconds % 60

    return (
        f"{hours:02d}:"
        f"{minutes:02d}:"
        f"{secs:02d}"
    )


def format_arrival(timestamp):

    if not timestamp:
        return "-"

    return datetime.fromtimestamp(
        timestamp
    ).strftime(
        "%d %b %Y, %I:%M:%S %p"
    )


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("## 🚗 ParkFlow")

    st.caption(
        "Parking Lot Management System"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Parking Slots",
            "Vehicles",
            "Search Vehicle"
        ]
    )

    st.divider()

    st.markdown("### System Capacity")

    st.metric(
        "Total Slots",
        MAX_SLOTS
    )


# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    '<div class="title">'
    'Parking Lot Management System'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Manage parking slots, vehicles, '
    'occupancy and parking duration.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================================
# DASHBOARD
# ==========================================================

if page == "Dashboard":

    occupied = (
        parking_lot.occupied_count()
    )

    available = (
        parking_lot.available_count()
    )

    percentage = (
        parking_lot.occupancy_percentage()
    )

    # -------------------------------
    # Statistics
    # -------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Slots",
            MAX_SLOTS
        )

    with col2:

        st.metric(
            "Occupied",
            occupied
        )

    with col3:

        st.metric(
            "Available",
            available
        )

    with col4:

        st.metric(
            "Occupancy",
            f"{percentage:.0f}%"
        )

    st.progress(
        percentage / 100,
        text=f"Occupancy: {percentage:.0f}%"
    )

    # ======================================================
    # QUICK ACTIONS
    # ======================================================

    st.subheader(
        "⚡ Quick Actions"
    )

    col1, col2 = st.columns(2)

    # ------------------------------------------------------
    # PARK VEHICLE
    # ------------------------------------------------------

    with col1:

        with st.form(
            "park_vehicle_form",
            clear_on_submit=True
        ):

            st.markdown(
                "### 🚘 Park Vehicle"
            )

            reg_number = st.text_input(
                "Registration Number",
                placeholder="TN01AB1234",
                max_chars=REG_NO_LEN - 1
            )

            park_button = st.form_submit_button(
                "Park Vehicle",
                use_container_width=True
            )

            if park_button:

                success, message = (
                    parking_lot.park_vehicle(
                        reg_number
                    )
                )

                if success:

                    st.success(message)

                else:

                    st.error(message)

    # ------------------------------------------------------
    # REMOVE VEHICLE
    # ------------------------------------------------------

    with col2:

        with st.form(
            "remove_vehicle_form",
            clear_on_submit=True
        ):

            st.markdown(
                "### 🚪 Remove Vehicle"
            )

            slot_number = st.number_input(
                "Slot Number",
                min_value=1,
                max_value=MAX_SLOTS,
                value=1,
                step=1
            )

            remove_button = st.form_submit_button(
                "Remove Vehicle",
                use_container_width=True
            )

            if remove_button:

                success, message, duration = (
                    parking_lot.remove_vehicle(
                        int(slot_number)
                    )
                )

                if success:

                    st.success(message)

                    st.info(
                        "Parked Duration: "
                        + format_duration(duration)
                    )

                else:

                    st.error(message)

    # ======================================================
    # PARKING STATUS
    # ======================================================

    st.subheader(
        "🅿️ Parking Status"
    )

    columns = st.columns(5)

    for index, slot in enumerate(
        parking_lot.slots
    ):

        with columns[index % 5]:

            if slot.occupied:

                st.html(
                    f"""
                    <div class="slot slot-busy">
                        <div class="slot-number">
                            SLOT {slot.slot_number}
                        </div>

                        <div class="slot-reg"> 
                            {slot.reg_number}
                        </div>

                        <div class="slot-status">
                            🔵 OCCUPIED
                        </div>
                    </div>
                    """
                )

            else:

                st.html(
                    f"""
                    <div class="slot slot-free">
                        <div class="slot-number">
                            SLOT {slot.slot_number}
                        </div>

                        <div class="slot-reg">
                            Available
                        </div>

                        <div class="slot-status">
                            🟢 FREE
                        </div>
                    </div>
                    """
                )


# ==========================================================
# PARKING SLOTS PAGE
# ==========================================================

elif page == "Parking Slots":

    st.subheader(
        "🅿️ All Parking Slots"
    )

    columns = st.columns(5)

    for index, slot in enumerate(
        parking_lot.slots
    ):

        with columns[index % 5]:

            if slot.occupied:

                st.html(
                    f"""
                    <div class="slot slot-busy">

                        <div class="slot-number">
                            SLOT {slot.slot_number}
                        </div>

                        <div class="slot-reg">
                            {slot.reg_number}
                        </div>

                        <div class="slot-status">
                            Arrival:<br>
                            {format_arrival(slot.arrival_time)}
                        </div>

                    </div>
                    """
                )

            else:

                st.html(
                    f"""
                    <div class="slot slot-free">

                        <div class="slot-number">
                            SLOT {slot.slot_number}
                        </div>

                        <div class="slot-reg">
                            Available
                        </div>

                        <div class="slot-status">
                            🟢 FREE
                        </div>

                    </div>
                    """
                )

    # ======================================================
    # REMOVE VEHICLE
    # ======================================================

    st.divider()

    st.subheader(
        "🚪 Remove Vehicle"
    )

    with st.form(
        "slot_remove_form"
    ):

        slot_number = st.number_input(
            "Enter Slot Number",
            min_value=1,
            max_value=MAX_SLOTS,
            value=1
        )

        remove = st.form_submit_button(
            "Remove Vehicle"
        )

        if remove:

            success, message, duration = (
                parking_lot.remove_vehicle(
                    int(slot_number)
                )
            )

            if success:

                st.success(message)

                st.info(
                    "Parked Duration: "
                    + format_duration(duration)
                )

            else:

                st.error(message)


# ==========================================================
# VEHICLES PAGE
# ==========================================================

elif page == "Vehicles":

    st.subheader(
        "🚗 Vehicle Management"
    )

    # ------------------------------------------------------
    # PARK
    # ------------------------------------------------------

    with st.form(
        "vehicle_page_form",
        clear_on_submit=True
    ):

        registration = st.text_input(
            "Registration Number",
            placeholder="Example: TN01AB1234",
            max_chars=REG_NO_LEN - 1
        )

        submit = st.form_submit_button(
            "Park Vehicle",
            use_container_width=True
        )

        if submit:

            success, message = (
                parking_lot.park_vehicle(
                    registration
                )
            )

            if success:

                st.success(message)

            else:

                st.error(message)

    st.divider()

    # ======================================================
    # TABLE
    # ======================================================

    st.subheader(
        "🚘 Currently Parked Vehicles"
    )

    occupied_slots = [
        slot
        for slot in parking_lot.slots
        if slot.occupied
    ]

    if not occupied_slots:

        st.info(
            "No vehicles are currently parked."
        )

    else:

        data = []

        for slot in occupied_slots:

            duration = format_duration(
                time.time()
                - slot.arrival_time
            )

            data.append(
                {
                    "Slot": slot.slot_number,
                    "Registration": slot.reg_number,
                    "Arrival": format_arrival(
                        slot.arrival_time
                    ),
                    "Duration": duration,
                    "Status": "Parked"
                }
            )

        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True
        )


# ==========================================================
# SEARCH PAGE
# ==========================================================

elif page == "Search Vehicle":

    st.subheader(
        "🔍 Search Vehicle"
    )

    with st.form(
        "search_form"
    ):

        registration = st.text_input(
            "Registration Number",
            placeholder="Enter registration number"
        )

        search_button = st.form_submit_button(
            "Search Vehicle",
            use_container_width=True
        )

    if search_button:

        vehicle = (
            parking_lot.search_vehicle(
                registration
            )
        )

        if vehicle is None:

            st.error(
                f"Vehicle "
                f"{registration.upper()} "
                f"was not found."
            )

        else:

            duration = format_duration(
                time.time()
                - vehicle.arrival_time
            )

            st.html(
                f"""
                <div class="result-card">

                    <h3>
                        🚗 {vehicle.reg_number}
                    </h3>

                    <p>
                        <b>Slot Number:</b>
                        {vehicle.slot_number}
                    </p>

                    <p>
                        <b>Arrival Time:</b>
                        {format_arrival(vehicle.arrival_time)}
                    </p>

                    <p>
                        <b>Current Duration:</b>
                        {duration}
                    </p>

                </div>
                """
            )