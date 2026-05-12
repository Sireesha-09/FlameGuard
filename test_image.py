from ultralytics import YOLO
import cv2

model = YOLO("models/fire_smoke_model.pt")

img = cv2.imread("fire_test.png")  # Put a real fire image here
results = model(img, conf=0.25)

results[0].show()