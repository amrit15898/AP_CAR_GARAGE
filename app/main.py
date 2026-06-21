from fastapi import FastAPI
from app.database import Base, engine
from fastapi.middleware.cors import CORSMiddleware
from app.models import Mechanic, Appointment
from app.routes import mechanic, appointment, chat


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production development, specify your React port (e.g., ["http://localhost:3000"])
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(mechanic.router)
app.include_router(appointment.router)
app.include_router(chat.router)


@app.get("/")
def home():
    return {
        "message" : "This route is creating for testing purpose only"
    }