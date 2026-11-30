# Smart Motor Health Monitoring System

## Overview
A Python-based Industrial Digitalization prototype that simulates motor operating conditions, monitors temperature and vibration, classifies motor health, logs sensor data and visualizes readings through a Streamlit dashboard.

## Features
- Simulated motor operating scenarios
- Temperature monitoring and classification
- Vibration monitoring and classification
- Combined motor health status assessment
- CSV-based sensor data logging
- Interactive dashboard using Streamlit
- Sensor data visualization using Pandas and Streamlit
- Scenario-based analysis

## System Architecture

Motor Simulation → Python Monitoring Logic → Health Classification → CSV Data Logging → Streamlit Dashboard

## Technologies Used
- Python
- Pandas
- Streamlit
- CSV
- Git & GitHub

## Simulated Scenarios
- Healthy
- High Load
- Vibration Anomaly
- Overheating
- Combined Anomaly

## Project Structure
```text
smart-motor-monitor/
├── motor_monitor.py
├── dashboard.py
├── motor_data.csv
├── README.md
└── .venv/
```

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/sparvindh/smart-motor-monitor.git
cd smart-motor-monitor
```

### 2. Install dependencies
```bash
pip install streamlit pandas
```

### 3. Generate simulated sensor data
```bash
python motor_monitor.py
```

### 4. Launch the dashboard
```bash
python -m streamlit run dashboard.py
```

## Disclaimer
This project is an educational software prototype using simulated sensor data. Temperature and vibration values, scenarios and thresholds are illustrative and are not validated industrial measurements, fault diagnoses or safety limits.

## Project Objective
Explore the fundamentals of industrial monitoring, sensor data processing, condition monitoring concepts, data logging and dashboard visualization as part of an Industrial Digitalization learning journey.
