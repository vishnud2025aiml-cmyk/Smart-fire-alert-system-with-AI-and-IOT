import serial
import time

ser = serial.Serial('COM5', 9600)  # change if needed
time.sleep(2)

print("Listening...")

while True:
    if ser.in_waiting > 0:
        data = ser.readline().decode(errors='ignore').strip()
        print("DATA:", data)