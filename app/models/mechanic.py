from app.database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship


class Mechanic(Base):
    __tablename__ = "mechanics"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    specialization = Column(String, index=True)
    experience_years = Column(Integer)
    appointments = relationship("Appointment", back_populates="mechanic")