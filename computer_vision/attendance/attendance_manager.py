
import sys
from pathlib import Path
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from pymongo.errors import DuplicateKeyError, PyMongoError

# Project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from backend.app.database import db

attendance_collection = db["attendance"]

INDIA_TIMEZONE = ZoneInfo("Asia/Kolkata")


def mark_attendance(student_id, student_name):

    now = datetime.now(INDIA_TIMEZONE)

    attendance_record = {
        "student_id": student_id,
        "student_name": student_name,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "status": "Present",
        "created_at": datetime.now(timezone.utc)
    }

    try:
        attendance_collection.insert_one(attendance_record)

        print("\nAttendance marked successfully!")
        print("Student ID:", student_id)
        print("Student Name:", student_name)
        print("Date:", attendance_record["date"])
        print("Time:", attendance_record["time"])

        return True

    except DuplicateKeyError:
        print("Attendance already marked today!")
        return False

    except PyMongoError as error:
        print("MongoDB attendance error:", error)
        return None


# Test the attendance manager
if __name__ == "__main__":

    student_id = input("Enter Student ID: ").strip()
    student_name = input("Enter Student Name: ").strip()

    if not student_id or not student_name:
        print("Student ID and name are required.")
    else:
        mark_attendance(student_id, student_name)
