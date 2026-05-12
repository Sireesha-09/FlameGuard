import cv2
from detection.yolo_fire_detector import detect_objects


def start_video_stream():
    cap = cv2.VideoCapture(0)
    

    print("🔥 FlameGuard Detection Started... Press 'q' to quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = detect_objects(frame)

        cv2.imshow("FlameGuard - Fire Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()