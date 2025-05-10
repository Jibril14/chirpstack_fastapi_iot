from models import DeviceData
from database import SessionLocal

def store_uplink_data(payload):
    db = SessionLocal()
    dev_eui = payload.get("devEUI", "")
    data = payload.get("object", {})
    device_data = DeviceData(dev_eui=dev_eui, data=data)
    db.add(device_data)
    db.commit()
    db.close()