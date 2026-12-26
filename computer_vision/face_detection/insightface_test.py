
import cv2
from insightface.app import FaceAnalysis

# Initialize InsightFace
print("Loading InsightFace model...")

app = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"]
)

# Prepare model for CPU execution
app.prepare(
    ctx_id=-1,
    det_size=(640, 640)
)

print("InsightFace model loaded successfully!")

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not access webcam.")
    exit()

print("SmartVision face detection started!")
print("Press Q to exit.")

while True:
    success, frame = camera.read()

    if not success:
        print("Error: Could not read webcam frame.")
        break

    # Detect faces
    faces = app.get(frame)

    face_count = len(faces)

    # Draw bounding boxes
    for face in faces:
        x1, y1, x2, y2 = map(int, face.bbox)
        confidence = float(face.det_score)

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        label = f"Face: {confidence:.2f}"

        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    # Display face count
    cv2.putText(
        frame,
        f"Faces Detected: {face_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("SmartVision - InsightFace Detection", frame)

    key = cv2.waitKey(1)

    if key != -1 and chr(key & 0xFF).lower() == "q":
        break

camera.release()
cv2.destroyAllWindows()

print("InsightFace detection stopped.")
