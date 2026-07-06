from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.investigation import Investigation

router = APIRouter(prefix="/api/investigations", tags=["investigations"])

@router.get("/")
async def get_investigations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    investigations = db.query(Investigation).offset(skip).limit(limit).all()
    return [inv.to_dict() for inv in investigations]

@router.get("/{investigation_id}")
async def get_investigation(investigation_id: str, db: Session = Depends(get_db)):
    investigation = db.query(Investigation).filter(Investigation.id == investigation_id).first()
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return investigation.to_dict()

@router.get("/alert/{alert_id}")
async def get_investigation_by_alert(alert_id: str, db: Session = Depends(get_db)):
    investigation = db.query(Investigation).filter(Investigation.alert_id == alert_id).first()
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return investigation.to_dict()
