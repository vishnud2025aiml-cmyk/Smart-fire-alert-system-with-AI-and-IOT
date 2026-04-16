import cv2
import time
from camera_module.fire_camera import detect_fire
from alert_module.fire_alert import send_alert
from location_module.fire_location import get_location_name
from utils.fire_utils import alert_cooldown
from utils.fire_sensor import read_sensor   # ✅ ADD THIS

def main():
    cap = cv2.VideoCapture(0)
    last_alert_time = 0
    cooldown = 60  # seconds between alerts

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        # 📷 Camera detection
        fire_detected, mask = detect_fire(frame)

        # 🔥 Sensor detection
        sensor_data = read_sensor()

        cv2.imshow("Fire Detection", frame)

        # ✅ ONLY trigger if BOTH sensor + camera are TRUE
        if sensor_data == "FIRE":
            print("🔥 Sensor detected fire!")

            if fire_detected:
                print("📷 Camera confirmed fire!")

                if alert_cooldown(last_alert_time, cooldown):

                    # 📍 Get location
                    location_name = get_location_name()

                    # 🚨 Send alert
                    send_alert(location_name)

                    last_alert_time = time.time()
                    print("🚨 ALERT SENT")

            else:
                print("⚠️ False alarm (camera rejected)")

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        time.sleep(1)  # small delay

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()