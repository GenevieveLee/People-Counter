from ultralytics import YOLO
import cv2
import cv2
print(cv2.__version__)

model = YOLO('yolov8n.pt')
results = model("Images/1.jpg", show=True)
# cv2.waitkey(0)