import streamlit as st
import pandas as pd
import time
# Local imports
import load_data
import graphs

# Load the data
data = load_data.load_data()

def graphs_page():
    st.title("Useful Graphs")
    st.subheader("Power Usage Graph")
    st.plotly_chart(graphs.power_graph(data))
    st.subheader("Commanded Torque Graph")
    st.plotly_chart(graphs.torque_graph(data))
    st.subheader("Calculated Torque Limit Graph")
    st.plotly_chart(graphs.torque_limit_graph(data))
    st.subheader("Torque Graph With Limit")
    st.plotly_chart(graphs.torque_with_limit(data))

# TODO: Add desired telemetry
# TODO: Add starting time option
# TODO: Fix units
# TODO: Add eye candy
def simulation_page():
    st.set_page_config(page_title="Car Telemetry", layout="wide")
    st.title("🏎️ Real-Time Car Telemetry")

    if st.button("Start Simulation"):
        # Create the empty placeholder for our UI loop
        placeholder = st.empty()
        # 50ms per row = 20 FPS. Render UI every 4th row (5 FPS) to prevent WebSocket lag.
        render_every_n_rows = 4
        # Keep track of history for a rolling chart
        history_speed = []
        history_throttle = []

        start_time = time.time()
        for step, (index, row) in enumerate(data.iterrows()):
            elapsed_seconds = step * 0.05
            # Background processing
            history_speed.append(row['INV_Motor_Speed'])
            history_throttle.append(row['Throttle_Pot1'])
            if len(history_speed) > 50:
                history_speed.pop(0)
                history_throttle.pop(0)
            # UI Rendering (slower refresh rate)
            if step % render_every_n_rows == 0:
                with placeholder.container():
                    st.subheader(f"Elapsed Time: {elapsed_seconds:.2f} s")
                    # 3 column dashboard layout
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric(label="Motor Speed (RPM)", value=f"{row['INV_Motor_Speed']:.0f}")
                        st.metric(label="Motor Temp (°C)", value=f"{row['INV_Motor_Temp']/10:.1f}")
                    with col2:
                        st.metric(label="Throttle Pos", value=f"{row['Throttle_Pot1']:.0f}")
                        st.metric(label="Steering Sensor", value=f"{row['Steering_Sensor']:.0f}")
                    with col3:
                        st.metric(label="Brake Pressure", value=f"{row['Brake_Transducer1']:.0f}")
                        st.metric(label="Pack Voltage (V)", value=f"{row['PACK_VOLTAGE']/10:.1f}")
                    st.divider()
                    st.caption("Live Telemetry (Last 2.5 Seconds)")
                    # Render a rolling chart of Motor Speed vs Throttle Position
                    chart_data = pd.DataFrame({
                        'Motor Speed (RPM)': history_speed,
                        'Throttle Pos': history_throttle
                    })
                    st.line_chart(chart_data)

            # 3. Pace the loop to match your exact 50ms telemetry interval
            target_time = start_time + elapsed_seconds
            sleep_duration = target_time - time.time()
            if sleep_duration > 0:
                time.sleep(sleep_duration)

        st.success("Simulation Complete!")

def split_runs_page():
    st.title("Split Runs")

# Page Setup
st.set_page_config(
    layout="wide",
)
pages = {
    "Pages": [
        st.Page(split_runs_page, title="Split Runs"),
        st.Page(graphs_page, title="Data Graphs"),
        st.Page(simulation_page, title="Car Simulation")
    ]
}
pg = st.navigation(pages)
pg.run()
