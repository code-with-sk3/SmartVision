
import numpy as np

from backend.app.database import db


students_collection = db["students"]


def load_registered_faces():

    students = students_collection.find(
        {},
        {
            "_id": 0,
            "student_id": 1,
            "student_name": 1,
            "embedding": 1
        }
    )

    registered_faces = []

    for student in students:

        embedding = student.get("embedding")

        if not embedding:
            continue

        registered_faces.append({
            "student_id": student["student_id"],
            "student_name": student["student_name"],
            "embedding": np.asarray(
                embedding,
                dtype=np.float32
            )
        })

    return registered_faces


def recognize_student(current_embedding, registered_faces):

    current_embedding = np.asarray(
        current_embedding,
        dtype=np.float32
    )

    best_student = None
    best_score = -1.0

    for student in registered_faces:

        registered_embedding = student["embedding"]

        if registered_embedding.shape != current_embedding.shape:
            continue

        similarity = float(
            np.dot(current_embedding, registered_embedding)
        )

        if similarity > best_score:

            best_score = similarity
            best_student = student

    return best_student, best_score
