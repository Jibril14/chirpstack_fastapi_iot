from fastapi import FastAPI, Request
from models import Base, DeviceData
from database import SessionLocal, engine
import db_manager

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/data")
async def receive_data(request: Request):
    payload = await request.json()
    db_manager.store_uplink_data(payload)
    return {"status": "ok"}

@app.get("/all")
def get_all_data():
    db = SessionLocal()
    data = db.query(DeviceData).all()
    return [{"dev_eui": d.dev_eui, "data": d.data, "time": d.received_at.isoformat()} for d in data]