from langchain_core.tools import tool
from datetime import datetime, date, time
from sqlalchemy.orm import Session
from app.database import sessionLocal
from app.models.appointment import Appointment
from app.models.mechanic import Mechanic

@tool
def get_available_mechanics_by_experise(expertise_needed: str, date_str: str) -> str:
    """
    Queries the database for mechanics matching a specific expertise and checks their open time slots 
    for a given date. Use this when the user mentions a car problem and a date.
    
    :param expertise_needed: Keywords like 'AC', 'Engine', 'Brakes', 'Gearbox' based on the user's car problem.
    :param date_str: The target date string in 'YYYY-MM-DD' format.
    """

    db: Session = sessionLocal()
    try:
        # 1. FIX: Changed strftime to strptime to correctly parse string input
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()

        # 2. Match mechanics via specialization column
        mechanics = db.query(Mechanic).filter(
            Mechanic.specialization.ilike(f"%{expertise_needed}%")
        ).all()

        if not mechanics:
            return f"We don't have specialized mechanics for {expertise_needed}."
        
        standard_slots = ["09:00", "11:00", "14:00", "16:00"]
        result_string = f"Available mechanics with '{expertise_needed}' expertise on {date_str}:\n"
        
        # 3. Loop through matching mechanics and check their booked appointments
        for mechanic in mechanics:
            booked_appointments = db.query(Appointment).filter(
                Appointment.mechanic_id == mechanic.id,
                Appointment.appointment_date == target_date
            ).all()
            
            # FIX: Changed appt.appointment_time to appt.start_time to match your Appointment model
            booked_hours = [appt.start_time.strftime("%H:%M") for appt in booked_appointments if appt.start_time]
            
            # Calculate open hours
            available_hours = [slot for slot in standard_slots if slot not in booked_hours]
            
            if available_hours:
                slots_text = ", ".join(available_hours)
                result_string += f"- {mechanic.name} (ID: {mechanic.id}) available at: {slots_text}\n"
            else:
                result_string += f"- {mechanic.name} (ID: {mechanic.id}) is fully booked on this day.\n"
                
        return result_string

    except ValueError:
        return "Error: Invalid date format provided to the tool. Please ensure it is YYYY-MM-DD."
    except Exception as e:
        return f"Database error occurred while fetching availability: {str(e)}"
    finally:
        db.close()