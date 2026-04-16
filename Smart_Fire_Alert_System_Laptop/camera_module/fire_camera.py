import cv2
import numpy as np

def detect_fire(frame):

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower = np.array([0,120,200])
    upper = np.array([35,255,255])

    mask = cv2.inRange(hsv, lower, upper)

    fire_pixels = cv2.countNonZero(mask)

    # 🔥 FIX: slightly reduce threshold (important)
    if fire_pixels > 800:   # was 1500 → too strict
        fire_detected = True
    else:
        fire_detected = False

    # 🔥 FIX: show mask (so you know camera is working)
    cv2.imshow("Fire Mask", mask)

    return fire_detected, mask