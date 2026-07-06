from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.alert import Alert
from datetime import datetime

router = APIRouter(prefix="/api/alerts", tags=["alerts"])

@router.get("/")
async def get_alerts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    alerts = db.query(Alert).offset(skip).limit(limit).all()
    return [alert.to_dict() for alert in alerts]

@router.get("/{alert_id}")
async def get_alert(alert_id: str, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert.to_dict()

@router.put("/{alert_id}/status")
async def update_alert_status(alert_id: str, status: str, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    alert.status = status
    alert.updated_at = datetime.utcnow()
    db.commit()
    return alert.to_dict()
