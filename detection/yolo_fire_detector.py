
import cv2
import time
import os
import requests
import pygame
from datetime import datetime
from ultralytics import YOLO

# 🔊 Init sound
pygame.mixer.init()

# 🔥 Load model
model = YOLO("models/fire_smoke_model.pt")

# ⚙️ SETTINGS
CONF_THRESHOLD = 0.6
FRAME_CONFIRMATION = 5
ALERT_COOLDOWN = 20
TELEGRAM_ENABLED = True

# 📱 Telegram (USE YOUR NEW TOKEN)
BOT_TOKEN = "8645363664:AAEdxjts9omBXLyrPekjAxfPfdM14Tr44bk"
CHAT_ID = "6269855599"

# 📂 Folder
os.makedirs("fire_evidence", exist_ok=True)

# 🔁 State
fire_frame_count = 0
last_alert_time = 0

# 🔊 Alarm
def play_alarm():
    pygame.mixer.music.load("alarm.mp3")
    pygame.mixer.music.play()

# 📸 Send image
def send_telegram_alert(image_path):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"

    with open(image_path, "rb") as photo:
        response = requests.post(
            url,
            data={"chat_id": CHAT_ID},
            files={"photo": photo}
        )

    print("Telegram photo:", response.text)

# 📹 Send video
def send_telegram_video(video_path):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendVideo"

    with open(video_path, "rb") as video:
        response = requests.post(
            url,
            data={"chat_id": CHAT_ID},
            files={"video": video}
        )

    print("Telegram video:", response.text)

# 🔥 Detection
def detect_fire(frame):
    global fire_frame_count, last_alert_time

    frame = cv2.resize(frame, (640, 480))
    results = model(frame, imgsz=416, conf=CONF_THRESHOLD, verbose=False)

    fire_detected = False

    for r in results:
        if r.boxes is None:
            continue

        for box in r.boxes:
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            label = model.names[cls]

            if label.lower() == "fire":
                fire_detected = True

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
                cv2.putText(
                    frame,
                    f"FIRE {conf:.2f}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

    # 🔁 Frame confirmation logic
    if fire_detected:
        fire_frame_count += 1
    else:
        fire_frame_count = 0

    # 🚨 Confirm fire
    if fire_frame_count >= FRAME_CONFIRMATION:
        if time.time() - last_alert_time > ALERT_COOLDOWN:

            print("🔥🔥🔥 FIRE CONFIRMED — ALERT TRIGGERED")

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            # 📸 Save image
            image_path = f"fire_evidence/fire_{timestamp}.jpg"
            cv2.imwrite(image_path, frame)

            # 🔊 Alarm
            play_alarm()

            # 📹 Record video (10 sec)
            video_path = f"fire_evidence/fire_{timestamp}.mp4"
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(video_path, fourcc, 20.0, (640, 480))

            record_start = time.time()

            while time.time() - record_start < 10:
                ret, rec_frame = cap.read()
                if not ret:
                    break

                rec_frame = cv2.resize(rec_frame, (640, 480))
                out.write(rec_frame)

            out.release()
            print("📹 Video recorded")

            # 📱 Send alerts
            if TELEGRAM_ENABLED:
                send_telegram_alert(image_path)
                send_telegram_video(video_path)

            last_alert_time = time.time()

    return frame

# 🎥 Camera
cap = cv2.VideoCapture(0)

print("🔥 Fire Detection System Started... Press 'q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = detect_fire(frame)

    cv2.imshow("FlameGuard AI", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()