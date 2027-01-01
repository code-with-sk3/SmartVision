
from fastapi import (
    FastAPI,
    HTTPException,
    Depends,
    status
)

from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel, Field, field_validator

from datetime import datetime
from zoneinfo import ZoneInfo

from pymongo.errors import PyMongoError

from backend.app.database import client, db

from backend.app.services.student_service import (
    get_all_students,
    get_student,
    register_student_details,
    delete_student,
    update_student
)

from backend.app.auth import (
    authenticate_admin,
    create_access_token,
    get_current_admin
)


app = FastAPI(
    title="SmartVision API",
    description="AI-Based Attendance and Monitoring System",
    version="1.0.0"
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:4173",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------
# Request Models
# -------------------------

class LoginRequest(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)


class StudentRegistration(BaseModel):
    student_id: str = Field(min_length=1, max_length=30)
    student_name: str = Field(min_length=2, max_length=100)

    @field_validator("student_id", "student_name")
    @classmethod
    def validate_not_empty(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty")

        return value


class StudentUpdate(BaseModel):
    student_name: str = Field(min_length=2, max_length=100)

    @field_validator("student_name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Student name cannot be empty")

        return value


# -------------------------
# Public Routes
# -------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to SmartVision API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    try:
        client.admin.command("ping")

        return {
            "api": "Healthy",
            "database": "Connected"
        }

    except Exception as error:
        return {
            "api": "Running",
            "database": "Disconnected",
            "error": str(error)
        }


# -------------------------
# Authentication
# -------------------------

@app.post("/auth/login")
def admin_login(login: LoginRequest):
    username = authenticate_admin(
        login.username,
        login.password
    )

    if not username:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    token = create_access_token(username)

    return {
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer",
        "username": username
    }


@app.get("/auth/me")
def get_admin_profile(
    current_admin: str = Depends(get_current_admin)
):
    return {
        "username": current_admin,
        "authenticated": True
    }


# -------------------------
# Student Routes
# -------------------------

@app.get("/students")
def get_students(
    page: int = 1,
    limit: int = 10,
    current_admin: str = Depends(get_current_admin)
):
    try:
        if page < 1 or limit < 1 or limit > 100:
            raise HTTPException(
                status_code=400,
                detail="Page must be at least 1 and limit must be between 1 and 100"
            )

        skip = (page - 1) * limit

        students = get_all_students(
            skip=skip,
            limit=limit
        )

        total_students = db["students"].count_documents({})

        return {
            "page": page,
            "limit": limit,
            "total_students": total_students,
            "total_pages": (
                total_students + limit - 1
            ) // limit,
            "students": students
        }

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Unable to fetch students from database"
        )


@app.get("/students/{student_id}")
def get_student_details(
    student_id: str,
    current_admin: str = Depends(get_current_admin)
):
    student = get_student(student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "student": student
    }


@app.post("/students/register")
def register_new_student(
    student: StudentRegistration,
    current_admin: str = Depends(get_current_admin)
):
    result = register_student_details(
        student.student_id.strip(),
        student.student_name.strip()
    )

    if not result["success"]:
        raise HTTPException(
            status_code=409,
            detail=result["message"]
        )

    return result


@app.put("/students/{student_id}")
def update_student_record(
    student_id: str,
    student: StudentUpdate,
    current_admin: str = Depends(get_current_admin)
):
    updated = update_student(
        student_id,
        student.student_name
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student updated successfully!",
        "student_id": student_id,
        "student_name": student.student_name
    }


@app.delete("/students/{student_id}")
def delete_student_record(
    student_id: str,
    current_admin: str = Depends(get_current_admin)
):
    deleted = delete_student(student_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully!",
        "student_id": student_id
    }


# -------------------------
# Attendance Routes
# -------------------------

@app.get("/attendance")
def get_attendance(
    current_admin: str = Depends(get_current_admin)
):
    try:
        attendance_collection = db["attendance"]

        records = list(
            attendance_collection.find(
                {},
                {"_id": 0}
            ).sort([
                ("date", -1),
                ("time", -1)
            ])
        )

        return {
            "total_records": len(records),
            "attendance": records
        }

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Unable to fetch attendance records from database"
        )


@app.get("/attendance/today")
def get_today_attendance(
    current_admin: str = Depends(get_current_admin)
):
    try:
        attendance_collection = db["attendance"]

        today = datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).strftime("%Y-%m-%d")

        records = list(
            attendance_collection.find(
                {"date": today},
                {"_id": 0}
            ).sort("time", -1)
        )

        return {
            "date": today,
            "total_present": len(records),
            "attendance": records
        }

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Unable to fetch today's attendance"
        )


@app.get("/attendance/student/{student_id}")
def get_student_attendance(
    student_id: str,
    current_admin: str = Depends(get_current_admin)
):
    try:
        attendance_collection = db["attendance"]

        records = list(
            attendance_collection.find(
                {"student_id": student_id},
                {"_id": 0}
            ).sort([
                ("date", -1),
                ("time", -1)
            ])
        )

        return {
            "student_id": student_id,
            "total_records": len(records),
            "attendance": records
        }

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Unable to fetch student attendance"
        )


@app.get("/attendance/student/{student_id}/summary")
def get_student_attendance_summary(
    student_id: str,
    current_admin: str = Depends(get_current_admin)
):
    try:
        attendance_collection = db["attendance"]

        total_present = attendance_collection.count_documents({
            "student_id": student_id,
            "status": "Present"
        })

        return {
            "student_id": student_id,
            "total_present": total_present
        }

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Unable to fetch attendance summary"
        )


@app.get("/attendance/date/{attendance_date}")
def get_attendance_by_date(
    attendance_date: str,
    current_admin: str = Depends(get_current_admin)
):
    try:
        try:
            datetime.strptime(
                attendance_date,
                "%Y-%m-%d"
            )

        except ValueError:
            raise HTTPException(
                status_code=400,
                detail="Invalid date format. Use YYYY-MM-DD"
            )

        attendance_collection = db["attendance"]

        records = list(
            attendance_collection.find(
                {"date": attendance_date},
                {"_id": 0}
            ).sort("time", -1)
        )

        return {
            "date": attendance_date,
            "total_present": len(records),
            "attendance": records
        }

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Unable to fetch attendance records"
        )
