
from datetime import datetime, timezone

from pymongo.errors import DuplicateKeyError

from backend.app.database import db

students_collection = db["students"]


def register_student(student_id, student_name, embedding):
    student = {
        "student_id": student_id,
        "student_name": student_name,
        "embedding": embedding.tolist(),
        "registered_at": datetime.now(timezone.utc)
    }

    try:
        students_collection.insert_one(student)
        return {
            "success": True,
            "message": "Student registered successfully!"
        }

    except DuplicateKeyError:
        return {
            "success": False,
            "message": "Student ID already exists!"
        }


def get_student(student_id):
    return students_collection.find_one(
        {"student_id": student_id},
        {"_id": 0, "embedding": 0}
    )


def get_all_students(skip=0, limit=10):
    return list(
        students_collection.find(
            {},
            {"_id": 0, "embedding": 0}
        )
        .skip(skip)
        .limit(limit)
    )


def student_exists(student_id):
    return students_collection.find_one(
        {"student_id": student_id},
        {"_id": 1}
    ) is not None

def register_student_details(student_id, student_name):
    student = {
        "student_id": student_id,
        "student_name": student_name,
        "registered_at": datetime.now(timezone.utc)
    }

    try:
        students_collection.insert_one(student)
        return {
            "success": True,
            "message": "Student registered successfully!"
        }

    except DuplicateKeyError:
        return {
            "success": False,
            "message": "Student ID already exists!"
        }

def delete_student(student_id):
    result = students_collection.delete_one(
        {"student_id": student_id}
    )

    return result.deleted_count > 0

def update_student(student_id, student_name):
    result = students_collection.update_one(
        {"student_id": student_id},
        {
            "$set": {
                "student_name": student_name
            }
        }
    )

    return result.matched_count > 0