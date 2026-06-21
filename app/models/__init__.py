# app/models/__init__.py

from app.database import Base
from app.models.mechanic import Mechanic
from app.models.appointment import Appointment  # Make sure the file name matches your actual file

# This registry collection helps ensure all models are explicitly bound to Base
__all__ = ["Base", "Mechanic", "Appointment"]