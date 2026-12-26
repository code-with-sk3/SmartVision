
import cv2
import json
import numpy as np

from pathlib import Path
from insightface.app import FaceAnalysis


# Locate registered student data
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = PROJECT_ROOT / "dataset" / "face_embeddings.json"

if not DATA_FILE.exists():
    print("Error: No registered student data found.")
    raise SystemExit


# Load registered students
with open(DATA_FILE, "r", encoding="utf-8") as file:
    students = json.load(file)

if not students:
    print("No students registered yet.")
    raise SystemExit


# Initialize InsightFace
print("Loading InsightFace model...")

app = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"]
)

app.prepare(ctx_id=-1, det_size=(640, 640))

print("Model loaded successfully!")


# Recognition threshold (initial value for testing)
THRESHOLD = 0.45

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not access webcam.")
    raise SystemExit

print("SmartVision face recognition started!")
print("Press Q to exit.")


while True:
    success, frame = camera.read()

    if not success:
        print("Could not read webcam frame.")
        break

    faces = app.get(frame)

    for face in faces:
        x1, y1, x2, y2 = map(int, face.bbox)

        current_embedding = face.normed_embedding

        best_score = -1
        best_student = None

        # Compare with registered students
        for student_id, student_data in students.items():

            registered_embedding = np.array(
                student_data["embedding"],
                dtype=np.float32
            )

            # Cosine similarity for normalized embeddings
            similarity = float(
                np.dot(current_embedding, registered_embedding)
            )

            if similarity > best_score:
                best_score = similarity
                best_student = student_data

        # Decide whether the face matches
        if best_student is not None and best_score >= THRESHOLD:
            label = (
                f"{best_student['student_name']} "
                f"({best_score:.2f})"
            )
            box_color = (0, 255, 0)
        else:
            label = "Unknown Person"
            box_color = (0, 0, 255)

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            box_color,
            2
        )

        cv2.putText(
            frame,
            label,
            (x1, max(y1 - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            box_color,
            2
        )

    cv2.imshow("SmartVision - Face Recognition", frame)

    key = cv2.waitKey(1)

    if key != -1 and chr(key & 0xFF).lower() == "q":
        break


camera.release()
cv2.destroyAllWindows()

print("Face recognition stopped.")
