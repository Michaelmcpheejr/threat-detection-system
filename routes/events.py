from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.event import Event
from datetime import datetime

router = APIRouter(prefix="/api/events", tags=["events"])

@router.get("/")
async def get_events(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    events = db.query(Event).offset(skip).limit(limit).all()
    return [event.to_dict() for event in events]

@router.post("/")
async def create_event(user_id: int, event_type: str, source_ip: str, location: str, success: bool, db: Session = Depends(get_db)):
    event = Event(user_id=user_id, event_type=event_type, timestamp=datetime.utcnow(), source_ip=source_ip, location=location, success=success)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event.to_dict()

@router.get("/user/{user_id}")
async def get_user_events(user_id: int, db: Session = Depends(get_db)):
    events = db.query(Event).filter(Event.user_id == user_id).all()
    return [event.to_dict() for event in events]
