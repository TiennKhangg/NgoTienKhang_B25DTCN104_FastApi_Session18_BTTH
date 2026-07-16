from database import Base
from sqlalchemy import Column, String, Integer,ForeignKey
from sqlalchemy.orm import relationship

class StudentModel(Base):
    __tablename__ = "students"
    id = Column(Integer,primary_key=True, autoincrement=True )
    full_name = Column(String(100), nullable=False)
    status = Column(String(100), nullable=False)
    department_id = Column(Integer,ForeignKey("departments.id"), unique=True)
    
    department = relationship("departments", back_populates="student")
