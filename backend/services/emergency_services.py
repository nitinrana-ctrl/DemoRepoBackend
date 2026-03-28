from backend.models.emergency_model import insert_emergency_alert
from backend.utils.maps import generate_maps_link

def create_emergency(data):
    print(f"data: {data}")
    # 🔥 Confidence check
    mapsURL = generate_maps_link(data.Latitude, data.Longitude)

    result = insert_emergency_alert(data)

    # 🔔 (later Firebase)
    print(f"🚨 Emergency Triggered: {mapsURL}")

    return {
        "ResponseId": result[0],
        "Status": result[1],
        "CreatedOn": result[2],
        "MapsURL": mapsURL
    }