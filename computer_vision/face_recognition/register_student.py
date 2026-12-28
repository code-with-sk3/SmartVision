
import cv2
import numpy as np
import sys

from pathlib import Path
from insightface.app import FaceAnalysis

# Project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Allow importing backend services
sys.path.insert(0, str(PROJECT_ROOT))

from backend.app.services.student_service import (
    register_student,
    student_exists
)

# Get student details
student_id = input("Enter Student ID: ").strip()
student_name = input("Enter Student Name: ").strip()

if not student_id or not student_name:
    print("Error: Student ID and name are required.")
    raise SystemExit

# Check whether student already exists
if student_exists(student_id):
    print("This Student ID is already registered in MongoDB.")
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
    camera.release()
    raise SystemExit

embeddings = []
required_samples = 5
registration_completed = False

print("\nFace Registration Started!")
print("Look at the camera.")
print("Press S to capture a face sample.")
print("Press Q to cancel registration.")

try:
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
                embeddings.append(embedding.astype(np.float32))

                print(
                    f"Sample {len(embeddings)}/{required_samples} captured."
                )

            elif key == "q":
                print("Registration cancelled.")
                break

        if len(embeddings) == required_samples:

            # Calculate average embedding
            average_embedding = np.mean(
                np.array(embeddings),
                axis=0
            )

            # Normalize the final embedding
            norm = np.linalg.norm(average_embedding)

            if norm == 0:
                print("Error: Invalid face embedding.")
                break

            average_embedding = average_embedding / norm

            # Save student directly in MongoDB
            result = register_student(
                student_id,
                student_name,
                average_embedding
            )

            if result["success"]:
                print("\nStudent registered successfully!")
                print("Student ID:", student_id)
                print("Student Name:", student_name)
                print("Face samples:", len(embeddings))
                print("Storage: MongoDB")
                registration_completed = True
            else:
                print("\nRegistration failed:", result["message"])

            break

finally:
    camera.release()
    cv2.destroyAllWindows()

if not registration_completed:
    print("Registration was not completed.")
