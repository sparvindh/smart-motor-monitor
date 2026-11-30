import random
import time
import csv
from datetime import datetime


def check_motor_temperature(temperature):
    if temperature >= 80:
        return "CRITICAL"
    elif temperature >= 70:
        return "WARNING"
    else:
        return "NORMAL"


def check_motor_vibration(vibration):
    if vibration >= 8:
        return "CRITICAL"
    elif vibration >= 6:
        return "WARNING"
    else:
        return "NORMAL"


def simulate_motor():
    scenarios = {
        "Healthy": (40, 65, 0.5, 3.0),
        "High Load": (60, 75, 2.0, 5.0),
        "Vibration Anomaly": (45, 70, 6.0, 10.0),
        "Overheating": (80, 90, 1.0, 5.0),
        "Combined Anomaly": (80, 90, 6.0, 10.0)
    }

    scenario = random.choice(list(scenarios.keys()))

    temp_min, temp_max, vib_min, vib_max = scenarios[scenario]

    temperature = random.randint(temp_min, temp_max)
    vibration = round(random.uniform(vib_min, vib_max), 2)

    return scenario, temperature, vibration


print("Smart Motor Monitoring System Started")

with open("motor_data.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Timestamp",
        "Scenario",
        "Temperature_C",
        "Vibration_mm_s",
        "Temperature_Status",
        "Vibration_Status",
        "Overall_Status"
    ])

    for reading in range(10):

        scenario, temperature, vibration = simulate_motor()

        temperature_status = check_motor_temperature(temperature)
        vibration_status = check_motor_vibration(vibration)

        if temperature_status == "CRITICAL" or vibration_status == "CRITICAL":
            motor_status = "CRITICAL"
        elif temperature_status == "WARNING" or vibration_status == "WARNING":
            motor_status = "WARNING"
        else:
            motor_status = "NORMAL"

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print("Scenario:", scenario)
        print("Temperature:", temperature, "C -", temperature_status)
        print("Vibration:", vibration, "mm/s -", vibration_status)
        print("Overall Motor Health:", motor_status)
        print("---------------------------")

        writer.writerow([
            timestamp,
            scenario,
            temperature,
            vibration,
            temperature_status,
            vibration_status,
            motor_status
        ])

        time.sleep(2)

print("Monitoring Completed")
print("Sensor data saved to motor_data.csv")