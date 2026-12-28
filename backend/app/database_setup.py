
import sys
from pathlib import Path

# Make database.py importable
APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))

from database import db, client


def setup_database():

    try:
        # Check MongoDB connection
        client.admin.command("ping")

        print("MongoDB connected successfully!")

        # Create collections if they do not exist
        existing_collections = db.list_collection_names()

        if "students" not in existing_collections:
            db.create_collection("students")
            print("Students collection created.")

        if "attendance" not in existing_collections:
            db.create_collection("attendance")
            print("Attendance collection created.")

        # Access collections
        students_collection = db["students"]
        attendance_collection = db["attendance"]

        # Create unique student ID index
        students_collection.create_index(
            "student_id",
            unique=True
        )

        # Prevent duplicate attendance for a student on a date
        attendance_collection.create_index(
            [
                ("student_id", 1),
                ("date", 1)
            ],
            unique=True
        )

        print("Database indexes created successfully!")
        print("SmartVision database setup completed.")

    except Exception as error:
        print("Database setup failed:", error)

    finally:
        client.close()


if __name__ == "__main__":
    setup_database()
