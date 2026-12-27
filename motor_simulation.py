import time
import random
import matplotlib.pyplot as plt

# Virtual Motor Parameters
temperature = 30
vibration = 1.0
rpm = 1500

time_data = []
temp_data = []
vibration_data = []
rpm_data = []

plt.ion()

fig, ax = plt.subplots(3, 1, figsize=(8, 8))

print("Virtual Motor Simulation Started")

for t in range(100):

    # Normal motor values
    temperature += random.uniform(-0.3, 0.5)
    vibration = random.uniform(0.8, 1.5)
    rpm = random.randint(1450, 1550)

    # Simulate abnormal motor condition
    if t > 60:
        temperature += random.uniform(0.5, 1.5)
        vibration = random.uniform(3, 6)
        rpm = random.randint(1100, 1300)

    # Motor Status
    if temperature > 70 or vibration > 3:
        status = "WARNING - Motor Abnormal"
    else:
        status = "NORMAL - Motor Healthy"

    print(
        f"Time: {t}s | "
        f"Temp: {temperature:.2f} C | "
        f"Vibration: {vibration:.2f} | "
        f"RPM: {rpm} | "
        f"Status: {status}"
    )

    time_data.append(t)
    temp_data.append(temperature)
    vibration_data.append(vibration)
    rpm_data.append(rpm)

    ax[0].clear()
    ax[1].clear()
    ax[2].clear()

    ax[0].plot(time_data, temp_data, color="red")
    ax[0].set_title("Motor Temperature")
    ax[0].set_ylabel("Temp (C)")

    ax[1].plot(time_data, vibration_data, color="blue")
    ax[1].set_title("Motor Vibration")
    ax[1].set_ylabel("Vibration")

    ax[2].plot(time_data, rpm_data, color="green")
    ax[2].set_title("Motor Speed")
    ax[2].set_ylabel("RPM")
    ax[2].set_xlabel("Time (seconds)")

    plt.tight_layout()
    plt.pause(0.1)

plt.ioff()
plt.show()

print("Simulation Completed")