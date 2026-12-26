
from ultralytics import YOLO
import cv2

# Load lightweight YOLO model
print("Loading YOLO model...")
model = YOLO("yolov8n.pt")

# Open laptop webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not access webcam.")
    exit()

print("SmartVision person detection started!")
print("Press Q to exit.")

while True:

    # Capture webcam frame
    success, frame = camera.read()

    if not success:
        print("Error: Could not read frame.")
        break

    # Run YOLO detection on CPU
    results = model.predict(
        source=frame,
        classes=[0],       # Class 0 represents person
        conf=0.5,
        device="cpu",
        verbose=False
    )

    # Get detection results
    result = results[0]

    # Draw bounding boxes
    person_count = 0

    for box in result.boxes:

        person_count += 1

        # Get bounding box coordinates
        x1, y1, x2, y2 = map(int, box.xyxy[0])

        # Get confidence score
        confidence = float(box.conf[0])

        # Draw rectangle
        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        # Display label
        label = f"Person {confidence:.2f}"

        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    # Display total person count
    cv2.putText(
        frame,
        f"People Detected: {person_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Display output
    cv2.imshow("SmartVision - YOLO Person Detection", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
camera.release()
cv2.destroyAllWindows()

print("Person detection stopped.")
