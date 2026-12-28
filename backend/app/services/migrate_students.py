
import json
from pathlib import Path
from datetime import datetime, timezone

from pymongo.errors import DuplicateKeyError

from backend.app.database import db


# Locate existing JSON file
PROJECT_ROOT = Path(__file__).resolve().parents[3]
JSON_FILE = PROJECT_ROOT / "dataset" / "face_embeddings.json"

students_collection = db["students"]


def migrate_students():

    if not JSON_FILE.exists():
        print("No existing JSON student data found.")
        return

    with open(JSON_FILE, "r", encoding="utf-8") as file:
        students_data = json.load(file)

    if not students_data:
        print("No students available for migration.")
        return

    migrated = 0
    skipped = 0

    for student_id, student_data in students_data.items():

        student = {
            "student_id": student_id,
            "student_name": student_data["student_name"],
            "embedding": student_data["embedding"],
            "registered_at": datetime.now(timezone.utc)
        }

        try:
            students_collection.insert_one(student)

            migrated += 1
            print(f"Migrated: {student_id}")

        except DuplicateKeyError:

            skipped += 1
            print(f"Skipped existing student: {student_id}")

    print("\nMigration completed!")
    print("Successfully migrated:", migrated)
    print("Skipped existing records:", skipped)


if __name__ == "__main__":
    try:
        migrate_students()
    finally:
        from backend.app.database import client
        client.close()
