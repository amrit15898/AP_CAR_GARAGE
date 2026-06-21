from pydantic import BaseModel

class MechanicCreate(BaseModel):
    name: str
    specialization: str
    experience_years: int


class MechanicResponse(BaseModel):
    id: int
    name: str
    specialization: str
    experience_years: int

    class Config:
        orm_mode = True

