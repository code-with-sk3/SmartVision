
import sys
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

# Project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from backend.app.database import db

attendance_collection = db["attendance"]

INDIA_TIMEZONE = ZoneInfo("Asia/Kolkata")


def view_attendance():

    # Fetch attendance records from MongoDB
    records = list(
        attendance_collection.find(
            {},
            {
                "_id": 0,
                "student_id": 1,
                "student_name": 1,
                "date": 1,
                "time": 1,
                "status": 1
            }
        ).sort([("date", -1), ("time", -1)])
    )

    if not records:
        print("No attendance records found in MongoDB.")
        return

    print("\n========== SMARTVISION ATTENDANCE REPORT ==========")

    print(f"\nTotal attendance records: {len(records)}")

    # Display all records
    print("\n{:<15} {:<20} {:<15} {:<12} {:<10}".format(
        "Student ID",
        "Student Name",
        "Date",
        "Time",
        "Status"
    ))

    print("-" * 75)

    for record in records:

        print("{:<15} {:<20} {:<15} {:<12} {:<10}".format(
            record.get("student_id", ""),
            record.get("student_name", ""),
            record.get("date", ""),
            record.get("time", ""),
            record.get("status", "")
        ))

    print("-" * 75)

    # Today's attendance summary
    today = datetime.now(INDIA_TIMEZONE).strftime("%Y-%m-%d")

    today_records = [
        record for record in records
        if record.get("date") == today
    ]

    unique_students = {
        record["student_id"] for record in today_records
    }

    print("\nToday's Summary")
    print("Date:", today)
    print("Total attendance records today:", len(today_records))
    print("Unique students present:", len(unique_students))


if __name__ == "__main__":
    view_attendance()
