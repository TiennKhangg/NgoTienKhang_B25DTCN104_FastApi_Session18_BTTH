from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import Course, Department, Enrollment, Student

def get_student_detail_service(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    department = (
        db.query(Department).filter(Department.id == student.department_id).first()
    )
    courses = []
    enrollments = db.query(Enrollment).filter(Enrollment.student_id == student.id).all()
    for enrollment in enrollments:

        course = db.query(Course).filter(Course.id == enrollment.course_id).first()

        if course:
            courses.append(course)
    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": department,
        "courses": courses,
    }

def create_enrollment_service(data, db: Session):

    student = db.query(Student).filter(Student.id == data.student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    if student.status != "ACTIVE":
        raise HTTPException(status_code=400, detail="Student is inactive")
    course = db.query(Course).filter(Course.id == data.course_id).first()
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    if course.status != "OPEN":
        raise HTTPException(status_code=400, detail="Course is closed")

    enrollment = (
        db.query(Enrollment)
        .filter(
            Enrollment.student_id == data.student_id,
            Enrollment.course_id == data.course_id,
        )
        .first()
    )
    if enrollment:
        raise HTTPException(
            status_code=400, detail="Student already enrolled in this course"
        )
    enrollment = Enrollment(student_id=data.student_id, course_id=data.course_id)
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    return enrollment