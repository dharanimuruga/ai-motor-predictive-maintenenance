import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from sklearn.ensemble import IsolationForest

st.set_page_config(
    page_title="AI Motor Health",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ AI-Based Predictive Maintenance")
st.subheader("ESP32 Virtual Motor Digital Twin")

# Train AI model using simulated healthy motor data
np.random.seed(42)

normal_data = np.column_stack([
    np.random.normal(32, 2, 500),
    np.random.normal(15, 5, 500),
    np.random.normal(1500, 30, 500)
])

model = IsolationForest(
    contamination=0.05,
    random_state=42
)

model.fit(normal_data)

# Dashboard controls
st.sidebar.header("Motor Simulation")

temp = st.sidebar.slider(
    "Temperature (°C)", 20, 100, 32
)

vibration = st.sidebar.slider(
    "Vibration (%)", 0, 100, 15
)

rpm = st.sidebar.slider(
    "Motor RPM", 0, 2000, 1500
)

# AI anomaly detection
prediction = model.predict(
    [[temp, vibration, rpm]]
)[0]

if temp >= 55 or vibration >= 70 or rpm < 1000:
    status = "CRITICAL - MOTOR FAULT"
elif prediction == -1 or temp >= 40 or vibration >= 40 or rpm < 1300:
    status = "WARNING - MOTOR ABNORMAL"
else:
    status = "NORMAL - MOTOR HEALTHY"

# Display values
c1, c2, c3 = st.columns(3)

c1.metric("Temperature", f"{temp} °C")
c2.metric("Vibration", f"{vibration} %")
c3.metric("Motor Speed", f"{rpm} RPM")

st.markdown("### Motor Health Status")

if "CRITICAL" in status:
    st.error(status)
elif "WARNING" in status:
    st.warning(status)
else:
    st.success(status)

st.write(
    "AI Anomaly Detection:",
    "Abnormal" if prediction == -1 else "Normal"
)

# Graph
df = pd.DataFrame({
    "Parameter": ["Temperature", "Vibration", "RPM"],
    "Value": [temp, vibration, rpm]
})

fig = go.Figure(
    go.Bar(
        x=df["Parameter"],
        y=df["Value"],
        text=df["Value"],
        textposition="auto"
    )
)

fig.update_layout(
    title="Live Motor Sensor Readings",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    "AI Motor Monitoring | ESP32 Digital Twin Prototype"
)