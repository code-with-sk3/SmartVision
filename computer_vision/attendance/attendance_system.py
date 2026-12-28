
import cv2
import sys

from pathlib import Path
from insightface.app import FaceAnalysis

# Project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from backend.app.services.face_service import (
    load_registered_faces
)

from computer_vision.attendance.attendance_manager import (
    mark_attendance
)


# Load registered students from MongoDB
print("Loading registered students from MongoDB...")

students = load_registered_faces()

if not students:
    print("No registered students found in MongoDB.")
    raise SystemExit

print("Registered students:", len(students))


# Initialize InsightFace
print("\nLoading InsightFace model...")

app = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"]
)

app.prepare(ctx_id=-1, det_size=(640, 640))

print("Model loaded successfully!")


# Recognition settings
THRESHOLD = 0.45
REQUIRED_FRAMES = 20
MIN_DETECTION_CONFIDENCE = 0.6

match_counts = {}
processed_ids = set()


# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not access webcam.")
    raise SystemExit

print("\nSmartVision Automatic Attendance Started!")
print("Press Q to exit.")


try:
    while True:

        success, frame = camera.read()

        if not success:
            print("Could not read webcam frame.")
            break

        faces = app.get(frame)

        current_matches = {}

        for face in faces:

            x1, y1, x2, y2 = map(int, face.bbox)
            detection_score = float(face.det_score)

            best_student = None
            best_score = -1.0

            if detection_score >= MIN_DETECTION_CONFIDENCE:

                current_embedding = face.normed_embedding

                # Compare with registered MongoDB embeddings
                for student in students:

                    similarity = float(
                        current_embedding @ student["embedding"]
                    )

                    if similarity > best_score:
                        best_score = similarity
                        best_student = student

            if best_student is not None and best_score >= THRESHOLD:

                student_id = best_student["student_id"]
                student_name = best_student["student_name"]

                current_matches[student_id] = best_student

                label = f"{student_name} ({best_score:.2f})"
                box_color = (0, 255, 0)

            else:
                label = "Unknown Person"
                box_color = (0, 0, 255)

            # Draw face rectangle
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
                0.6,
                box_color,
                2
            )

        # Update consecutive match counts once per frame
        for student_id in list(match_counts.keys()):

            if student_id not in current_matches:
                match_counts[student_id] = 0

        for student_id, student in current_matches.items():

            match_counts[student_id] = (
                match_counts.get(student_id, 0) + 1
            )

            if (
                match_counts[student_id] >= REQUIRED_FRAMES
                and student_id not in processed_ids
            ):

                result = mark_attendance(
                    student_id,
                    student["student_name"]
                )

                # True = marked; False = already marked.
                # None = database error, so allow a later retry.
                if result is not None:
                    processed_ids.add(student_id)

        # Display information
        cv2.putText(
            frame,
            f"Faces Detected: {len(faces)}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Attendance Processed: {len(processed_ids)}",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.imshow(
            "SmartVision - Automatic Attendance",
            frame
        )

        key = cv2.waitKey(1)

        if key != -1 and chr(key & 0xFF).lower() == "q":
            break

finally:
    camera.release()
    cv2.destroyAllWindows()

print("\nAutomatic Attendance Stopped.")
