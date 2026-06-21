from pydantic import BaseModel
from datetime import datetime

class AppointmentCreate(BaseModel):
    mechanic_id: int
    customer_name: str
    appointment_date: datetime
    start_time: datetime
    end_time: datetime
    issue_description: str


class AppointmentResponse(BaseModel):
    id: int
    mechanic_id: int
    customer_name: str
    appointment_date: datetime
    start_time: datetime
    end_time: datetime
    issue_description: str
    status: str

