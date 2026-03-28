from fastapi import APIRouter, HTTPException
from backend.schemas.emergency_schema import IEmergencyModel
from backend.services.emergency_services import create_emergency
from backend.models.emergency_model import get_emergencies_details, update_status

router = APIRouter(prefix="/emergency", tags=["Emergency"])

# ✅ POST /emergency
import traceback

@router.post("/AddEditEmergencyAlert")
def create_alert(data: IEmergencyModel):
    try:
        return create_emergency(data)
    except Exception as e:
        # print("--- FULL ERROR START ---")
        # print(traceback.format_exc()) # This prints the EXACT line and reason for failure
        # print("--- FULL ERROR END ---")
        raise HTTPException(400, str(e))

# ✅ GET /emergency
@router.get("/")
def list_alerts():
    return get_emergencies_details()

# ✅ PATCH /emergency/{id}
@router.patch("/{id}")
def update_alert(AlertId: int, Status: str):
    result = update_status(AlertId, Status)

    if not result:
        raise HTTPException(404, "Emergency not found")

    return {
        "id": result[0],
        "status": result[1]
    }