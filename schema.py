from datetime import datetime
from pydantic import BaseModel

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime

    model_config = {"from_attributes": True}
class DepartmentResponse(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentResponse
    courses: list[CourseResponse]
class CourseResponse(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
