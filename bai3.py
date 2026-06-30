from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]

registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]


class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int


@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def create_registration(registration_data: RegistrationCreate):
    student_exists = False
    for student in students:
        if student["id"] == registration_data.student_id:
            student_exists = True
            break

    if not student_exists:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    selected_course = None
    for course in courses:
        if course["id"] == registration_data.course_id:
            selected_course = course
            break

    if selected_course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )

    for reg in registrations:
        if reg["student_id"] == registration_data.student_id and reg["course_id"] == registration_data.course_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Student already registered this course"
            )

    current_enrollment = 0
    for reg in registrations:
        if reg["course_id"] == registration_data.course_id:
            current_enrollment += 1

    if current_enrollment >= selected_course["capacity"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course is full"
        )

    new_id = 1
    if registrations:
        new_id = registrations[-1]["id"] + 1

    new_registration = {
        "id": new_id,
        "student_id": registration_data.student_id,
        "course_id": registration_data.course_id
    }

    registrations.append(new_registration)

    return {
        "message": "Registration created successfully",
        "data": new_registration
    }
