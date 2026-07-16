from database import Base
from sqlalchemy import Column, String, Integer,ForeignKey
from sqlalchemy.orm import relationship

class CouresModel(Base):
    __tablename__ = "coures"
    id = Column(Integer,primary_key=True, autoincrement=True )
    name = Column(String(100), nullable=False)
