import enum
from sqlalchemy.orm import relationship 
from app.database import Base
from app.models.mechanic import Mechanic
from sqlalchemy import Column, Integer, String, ForeignKey,DateTime, Date, Enum


class AppointmentStatus(str, enum.Enum):
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELED = "canceled"
    IN_PROGRESS = "in_progress"



class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    mechanic_id = Column(Integer, ForeignKey("mechanics.id"))
    customer_name = Column(String)
    vechile_model = Column(String)
    issue_description = Column(String)
    appointment_date = Column(Date)
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    status = Column(
        Enum(AppointmentStatus, enum_class=AppointmentStatus, native_enum=False), 
        default=AppointmentStatus.SCHEDULED, 
        nullable=False
    )
    mechanic = relationship("Mechanic", back_populates="appointments")