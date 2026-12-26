
import cv2
import json
import numpy as np

from pathlib import Path
from datetime import datetime, timezone
from insightface.app import FaceAnalysis


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "dataset"
DATA_FILE = DATA_DIR / "face_embeddings.json"

DATA_DIR.mkdir(parents=True, exist_ok=True)


# Get student details
student_id = input("Enter Student ID: ").strip()
student_name = input("Enter Student Name: ").strip()

if not student_id or not student_name:
    print("Error: Student ID and name are required.")
    raise SystemExit

# Load existing registrations
if DATA_FILE.exists():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        students = json.load(file)
else:
    students = {}

if student_id in students:
    print("This Student ID is already registered.")
    raise SystemExit


# Initialize InsightFace
print("Loading InsightFace model...")

app = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"]
)

app.prepare(ctx_id=-1, det_size=(640, 640))

print("Model loaded successfully!")


# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not access webcam.")
    raise SystemExit


embeddings = []
required_samples = 5

print("\nFace Registration Started!")
print("Look at the camera.")
print("Press S to capture a face sample.")
print("Press Q to cancel registration.")

while True:
    success, frame = camera.read()

    if not success:
        print("Could not read webcam frame.")
        break

    faces = app.get(frame)

    for face in faces:
        x1, y1, x2, y2 = map(int, face.bbox)

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

    message = f"Samples: {len(embeddings)}/{required_samples}"

    cv2.putText(
        frame,
        message,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.imshow("SmartVision - Student Registration", frame)

    key = cv2.waitKey(1)

    if key != -1:
        key = chr(key & 0xFF).lower()

        if key == "s":
            if len(faces) != 1:
                print("Please ensure exactly one face is visible.")
                continue

            face = faces[0]

            if float(face.det_score) < 0.6:
                print("Face detection confidence is low. Try again.")
                continue

            embedding = face.normed_embedding

            embeddings.append(embedding.astype(float).tolist())

            print(
                f"Sample {len(embeddings)}/{required_samples} captured."
            )

        elif key == "q":
            print("Registration cancelled.")
            break

    if len(embeddings) == required_samples:
        # Average the five embeddings
        average_embedding = np.mean(
            np.array(embeddings),
            axis=0
        )

        # Normalize the final embedding
        average_embedding = (
            average_embedding / np.linalg.norm(average_embedding)
        )

        # Save student information
        students[student_id] = {
            "student_name": student_name,
            "embedding": average_embedding.tolist(),
            "registered_at": datetime.now(timezone.utc).isoformat()
        }

        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        print("\nStudent registered successfully!")
        print("Student ID:", student_id)
        print("Student Name:", student_name)
        print("Face samples:", len(embeddings))
        print("Saved location:", DATA_FILE)

        break


camera.release()
cv2.destroyAllWindows()
