import cv2
import numpy as np
import pyautogui
import time
import math

import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# =========================
# LOAD MODEL
# =========================
model_path = "hand_landmarker.task"

base_options = python.BaseOptions(model_asset_path=model_path)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1
)

detector = vision.HandLandmarker.create_from_options(options)

# =========================
# INIT
# =========================
cap = cv2.VideoCapture(0)

wScr, hScr = pyautogui.size()

smoothening = 10
plocX, plocY = 0, 0

# Gesture states
dragging = False
clicking = False
pinch_history = []

# Timing
last_click_time = 0
gesture_delay = 0.4

# Smoothing memory
prev_x, prev_y = 0, 0

# =========================
# MAIN LOOP
# =========================
while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    h, w, _ = img.shape

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    result = detector.detect(mp_image)

    if result.hand_landmarks:
        hand = result.hand_landmarks[0]

        # ===== LANDMARKS =====
        x1, y1 = int(hand[8].x * w), int(hand[8].y * h)   # index
        x2, y2 = int(hand[4].x * w), int(hand[4].y * h)   # thumb
        x3, y3 = int(hand[12].x * w), int(hand[12].y * h) # middle

        # ===== SMOOTH FINGER =====
        if prev_x == 0 and prev_y == 0:
            prev_x, prev_y = x1, y1

        alpha = 0.7
        x1 = int(alpha * x1 + (1 - alpha) * prev_x)
        y1 = int(alpha * y1 + (1 - alpha) * prev_y)
        prev_x, prev_y = x1, y1

        # ===== DRAW =====
        cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
        cv2.circle(img, (x2, y2), 10, (0, 255, 255), cv2.FILLED)
        cv2.circle(img, (x3, y3), 10, (255, 255, 0), cv2.FILLED)
        cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 2)

        # ===== MOVE CURSOR =====
        x_screen = np.interp(x1, (0, w), (0, wScr))
        y_screen = np.interp(y1, (0, h), (0, hScr))

        clocX = plocX + (x_screen - plocX) / smoothening
        clocY = plocY + (y_screen - plocY) / smoothening

        pyautogui.moveTo(clocX, clocY)
        plocX, plocY = clocX, clocY

        # ===== DISTANCES =====
        pinch_dist = math.hypot(x2 - x1, y2 - y1)
        two_finger_dist = math.hypot(x3 - x1, y3 - y1)

        # ===== PINCH SMOOTHING =====
        pinch_history.append(pinch_dist)
        if len(pinch_history) > 5:
            pinch_history.pop(0)

        avg_pinch = sum(pinch_history) / len(pinch_history)
        current_time = time.time()

        # =========================
        # GESTURE PRIORITY SYSTEM
        # =========================

        # 1️⃣ RIGHT CLICK
        if avg_pinch < 15:
            if current_time - last_click_time > gesture_delay:
                pyautogui.rightClick()
                last_click_time = current_time
                cv2.putText(img, "RIGHT CLICK", (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

        # 2️⃣ DRAG
        elif avg_pinch < 25:
            if not dragging:
                pyautogui.mouseDown()
                dragging = True
            cv2.putText(img, "DRAG", (50, 150),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 3)

        # 3️⃣ CLICK
        elif avg_pinch < 35:
            if not clicking and current_time - last_click_time > gesture_delay:
                pyautogui.click()
                last_click_time = current_time
                clicking = True
            cv2.putText(img, "CLICK", (50, 200),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

        # Reset click state
        elif avg_pinch > 45:
            clicking = False

        # 4️⃣ SCROLL
        elif two_finger_dist > 60:
            dy = y3 - y1
            if abs(dy) > 15:
                pyautogui.scroll(-int(dy * 2))
                cv2.putText(img, "SCROLL", (50, 250),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 3)

        # 5️⃣ MOVE DEFAULT (release drag)
        else:
            if dragging:
                pyautogui.mouseUp()
                dragging = False

    # =========================
    # DISPLAY
    # =========================
    cv2.imshow("AI Virtual Mouse", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()