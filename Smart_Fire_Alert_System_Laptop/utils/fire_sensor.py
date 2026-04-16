# utils/fire_sensor.py

import serial
import time

# 🔌 Initialize serial connection
try:
    ser = serial.Serial('COM5', 9600, timeout=1)  # 🔴 Change COM port if needed
    time.sleep(2)  # ⏳ Wait for Arduino to reset
    print("✅ Connected to Arduino on COM5")
except Exception as e:
    print("⚠️ Serial connection error:", e)
    ser = None


def read_sensor():
    """
    Reads data from Arduino.
    Returns:
        "FIRE" → if fire detected
        "SAFE" → if no fire
        None   → if no data / error
    """
    if ser is None:
        return None

    try:
        # ✅ Check if data is available
        if ser.in_waiting > 0:
            data = ser.readline().decode(errors='ignore').strip()

            # ✅ Ignore empty lines
            if data:
                print("Sensor:", data)

                if data == "FIRE":
                    return "FIRE"
                elif data == "SAFE":
                    return "SAFE"

    except Exception as e:
        print("⚠️ Read error:", e)

    return None