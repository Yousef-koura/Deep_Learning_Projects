import cv2
from ultralytics import YOLO

# 1. Load the trained model
model = YOLO(r"..\runs\baseline_aug\weights\best.pt")

# 2. Open the video
video_path_0 = r"..\videos\video_00.mp4"
video_path_1 = r"..\videos\video_01.mp4"

cap = cv2.VideoCapture(video_path_0)

if not cap.isOpened():
    raise ValueError("Could not open video.")


cv2.namedWindow("Construction Safety Detection", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Construction Safety Detection", 800, 800)

# 3. Process video frame by frame
while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Run YOLO inference
    results = model.predict(
        frame,
        imgsz=640,
        conf=0.25,
        verbose=False
    )

    # Draw bounding boxes and labels
    annotated_frame = results[0].plot()

    # Display the output
    cv2.imshow("Construction Safety Detection", annotated_frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# 4. Release resources
cap.release()
cv2.destroyAllWindows()
