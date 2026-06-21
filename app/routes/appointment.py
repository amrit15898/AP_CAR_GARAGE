from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models.appointment import Appointment, AppointmentStatus
from app.schemas.appointment import AppointmentCreate, AppointmentResponse


router = APIRouter(
    prefix="/appointment"
)

@router.post("/", response_model=AppointmentCreate)
def create_appointment(appointment: AppointmentCreate, db:Session = Depends(get_db)):
    db_appointment = Appointment(
        mechanic_id=appointment.mechanic_id,
        customer_name=appointment.customer_name,
        appointment_date=appointment.appointment_date.date(),
        start_time=appointment.start_time,
        end_time=appointment.end_time,
        issue_description=appointment.issue_description,
        status=AppointmentStatus.SCHEDULED
    )
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment


@router.get("/", response_model=list[AppointmentResponse])
def get_appointments(db: Session = Depends(get_db)):
    appointments = db.query(Appointment).all()
    return appointments

