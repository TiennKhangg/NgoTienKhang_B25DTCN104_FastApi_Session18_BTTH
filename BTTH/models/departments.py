from database import Base
from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship


class DepartmentsModel(Base):
    __tablename__ = "departments"
    id = Column(Integer,primary_key=True, autoincrement=True )
    name = Column(String(100), nullable=False)

    student = relationship("students", back_populates="department")