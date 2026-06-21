from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.mechanic import MechanicCreate, MechanicResponse
from app.models.mechanic import Mechanic
from app.dependencies import get_db


router = APIRouter(
    prefix="/mechanics",
    tags=["Mechanics"]
)

@router.post("/", response_model=MechanicResponse)
def create_mechanic(mechanic: MechanicCreate, db: Session = Depends(get_db)):
    db_mechanic = Mechanic(
        name=mechanic.name,
        specialization=mechanic.specialization,
        experience_years=mechanic.experience_years
    )
    db.add(db_mechanic)
    db.commit()
    db.refresh(db_mechanic)
    return db_mechanic


@router.get("/", response_model=list[MechanicResponse])
def get_mechanics(db: Session = Depends(get_db)):
    mechanics = db.query(Mechanic).all()
    return mechanics