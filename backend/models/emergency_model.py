from backend.core.db import get_connection

def insert_emergency_alert(data):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO EmergencyEventMaster (
                EventId, 
                UserId, 
                Latitude, 
                Longitude, 
                Status,
                CreatedOn,
                ModifiedOn
            )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING UserId, Status, CreatedOn;
    """, (data.EventId,data.UserId, data.Latitude, data.Longitude, data.Status, data.CreatedOn, data.ModifiedOn))

    result = cur.fetchone()
    conn.commit()

    cur.close()
    conn.close()

    return result


def get_emergencies_details():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM emergencies ORDER BY CreatedOn DESC;")
    data = cur.fetchall()

    cur.close()
    conn.close()

    return data


def update_status(emergency_id, status):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE emergencies
        SET Status=%s
        WHERE UserId=%s
        RETURNING UserId, Status;
    """, (status, emergency_id))

    result = cur.fetchone()
    conn.commit()

    cur.close()
    conn.close()

    return result