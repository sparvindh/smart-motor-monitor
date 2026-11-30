
def check_motor_temperature(temperature):
    if temperature >= 80:
        return "CRITICAL - Stop and inspect motor!"
    elif temperature >= 70:
        return "WARNING - Motor temperature is high!"
    else:
        return "NORMAL - Motor is operating normally."


motor_temperature = 81

status = check_motor_temperature(motor_temperature)

print("Motor Temperature:", motor_temperature, "C")
print("Motor Status:", status)
