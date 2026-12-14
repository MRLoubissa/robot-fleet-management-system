

import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Robot Fleet Management System",
    page_icon=None,
    layout="wide"
)

CSV_FILE = Path("robots.csv")
COLUMNS = ["name", "battery", "distance", "hours"]

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #101827;
}

h1, h2, h3 {
    color: #F1F5F9;
}

p, label {
    color: #CBD5E1;
}

[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #334155;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

.stButton button {
    border-radius: 8px;
    font-weight: bold;
}

[data-testid="stDataEditor"] {
    background-color: #1E293B;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD ROBOT DATA
# --------------------------------------------------

def load_data():
    if not CSV_FILE.exists():
        return pd.DataFrame(columns=COLUMNS)

    return pd.read_csv(CSV_FILE, sep=";")


robots = load_data()

# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("Robot Fleet Management System")

st.caption("Autonomous Robot Fleet Monitoring Dashboard")

st.divider()

# --------------------------------------------------
# ROBOT FLEET MANAGEMENT
# --------------------------------------------------

st.subheader("Fleet Management")

st.write(
    "Edit existing robots, add new robots or remove robots."
)

edited_robots = st.data_editor(
    robots,
    num_rows="dynamic",
    width="stretch",
    key="robot_editor",
    column_config={
        "name": st.column_config.TextColumn(
            "Robot Name",
            help="Enter the robot identifier",
            required=True
        ),
        "battery": st.column_config.NumberColumn(
            "Battery Level (%)",
            min_value=0,
            max_value=100,
            step=1,
            required=True
        ),
        "distance": st.column_config.NumberColumn(
            "Distance (km)",
            min_value=0,
            step=1,
            required=True
        ),
        "hours": st.column_config.NumberColumn(
            "Operating Hours",
            min_value=0,
            step=1,
            required=True
        )
    }
)

# --------------------------------------------------
# PREPARE LIVE DATA
# --------------------------------------------------

live_robots = edited_robots.copy()

live_robots["name"] = (
    live_robots["name"]
    .fillna("")
    .astype(str)
    .str.strip()
)

live_robots = live_robots[
    live_robots["name"] != ""
].copy()

for column in ["battery", "distance", "hours"]:
    live_robots[column] = pd.to_numeric(
        live_robots[column],
        errors="coerce"
    )

valid_robots = live_robots.dropna(
    subset=["battery", "distance", "hours"]
).copy()

# --------------------------------------------------
# SAVE CHANGES
# --------------------------------------------------

if st.button("Save Changes", type="primary"):

    save_data = live_robots.copy()

    if save_data[
        ["battery", "distance", "hours"]
    ].isna().any().any():

        st.error(
            "Please complete all numeric fields before saving."
        )

    elif save_data["name"].duplicated().any():

        st.error(
            "Robot names must be unique."
        )

    elif (
        (save_data["battery"] < 0).any()
        or (save_data["battery"] > 100).any()
        or (save_data[["distance", "hours"]] < 0).any().any()
    ):

        st.error(
            "Please enter valid robot values."
        )

    else:

        save_data = save_data[COLUMNS]

        save_data.to_csv(
            CSV_FILE,
            sep=";",
            index=False
        )

        st.success(
            "Robot data successfully saved to robots.csv."
        )

        st.rerun()

# --------------------------------------------------
# LIVE FLEET PERFORMANCE
# --------------------------------------------------

st.divider()

st.subheader("Live Fleet Performance")

total_robots = len(valid_robots)

if total_robots > 0:

    average_battery = valid_robots["battery"].mean()
    total_distance = valid_robots["distance"].sum()

    operational = (
        valid_robots["battery"] > 40
    ).sum()

    warning = (
        (valid_robots["battery"] >= 20)
        & (valid_robots["battery"] <= 40)
    ).sum()

    alert = (
        valid_robots["battery"] < 20
    ).sum()

else:

    average_battery = 0
    total_distance = 0
    operational = 0
    warning = 0
    alert = 0

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Robots",
    total_robots
)

col2.metric(
    "Average Battery Level",
    f"{average_battery:.1f}%"
)

col3.metric(
    "Total Distance",
    f"{total_distance:.0f} km"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Operational Robots",
    int(operational)
)

col5.metric(
    "Robots in Warning",
    int(warning)
)

col6.metric(
    "Robots in Alert",
    int(alert)
)

# --------------------------------------------------
# ROBOT STATUS OVERVIEW
# --------------------------------------------------

st.divider()

st.subheader("Robot Status Overview")

if total_robots > 0:

    status_data = pd.DataFrame({
        "Robot Status": [
            "Operational",
            "Warning",
            "Alert"
        ],
        "Number of Robots": [
            operational,
            warning,
            alert
        ]
    })

    st.bar_chart(
        status_data,
        x="Robot Status",
        y="Number of Robots"
    )

else:

    st.info("No robot data available.")

# --------------------------------------------------
# BATTERY LEVEL ANALYSIS
# --------------------------------------------------

st.divider()

st.subheader("Battery Level Analysis")

if total_robots > 0:

    battery_data = valid_robots.set_index(
        "name"
    )[["battery"]]

    st.bar_chart(
        battery_data,
        y="battery"
    )

    st.caption(
        "Battery levels are displayed as percentages."
    )

else:

    st.info("No battery data available.")

# --------------------------------------------------
# ROBOT DISTANCE ANALYSIS
# --------------------------------------------------

st.divider()

st.subheader("Robot Distance Analysis")

if total_robots > 0:

    distance_data = valid_robots.set_index(
        "name"
    )[["distance"]]

    st.bar_chart(
        distance_data,
        y="distance"
    )

    st.caption(
        "Total distance travelled by each robot, in kilometres."
    )

else:

    st.info("No distance data available.")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Robot Fleet Management System | Fleet Monitoring and Analytics"
)


