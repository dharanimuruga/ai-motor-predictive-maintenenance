# AI-Based Motor Predictive Maintenance (ESP32 Digital Twin)

Real-time motor health monitoring and predictive maintenance prototype combining a **Python/Streamlit digital twin dashboard** with an **ESP32 hardware simulation (Wokwi)**.

## Features
- **Live Telemetry & Digital Twin:** Tracks Temperature, Vibration, and RPM with instant Normal / Warning / Abnormal status alerts.
- **Hardware Simulation (Wokwi):** ESP32 circuit logic with potentiometers, LED indicator, and buzzer alerts.
- **Visualization:** Interactive dashboard and simulation trend graphs.

## Project Structure
```text
Motor_maintenance/
├── motor_dashboard.py
├── motor_simulation.py
├── requirements.txt
├── README.md
└── screenshots/
    | Normal State | Abnormal State | Fault State |
| :---: | :---: | :---: |
| ![Motor Normal](motor%20normal.png) | ![Motor Abnormal](motor%20abnormal.png) | ![Motor Fault](motor%20fault.png) |

| Simulation Graph | Wokwi Simulation |
| :---: | :---: |
| ![Simulation Graph](simulation%20graph.png) | ![Wokwi Simulation](wokwi%20simulation.png) |
## Setup & Run
py -m pip install -r requirements.txt
py -m streamlit run motor_dashboard.py
