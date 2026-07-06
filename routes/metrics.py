from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database.db import get_db
from models.alert import Alert

router = APIRouter(prefix="/api/metrics", tags=["metrics"])

@router.get("/")
async def get_metrics(db: Session = Depends(get_db)):
    total_alerts = db.query(func.count(Alert.id)).scalar() or 0
    critical_alerts = db.query(func.count(Alert.id)).filter(Alert.severity == 'Critical').scalar() or 0
    major_alerts = db.query(func.count(Alert.id)).filter(Alert.severity == 'Major').scalar() or 0
    minor_alerts = db.query(func.count(Alert.id)).filter(Alert.severity == 'Minor').scalar() or 0
    remediated = db.query(func.count(Alert.id)).filter(Alert.status == 'Remediated').scalar() or 0
    investigating = db.query(func.count(Alert.id)).filter(Alert.status == 'Investigating').scalar() or 0
    avg_detection_time = db.query(func.avg(Alert.detection_time_ms)).scalar() or 0
    avg_response_time = db.query(func.avg(Alert.response_time_ms)).scalar() or 0
    
    return {
        'total_alerts': total_alerts,
        'critical_alerts': critical_alerts,
        'major_alerts': major_alerts,
        'minor_alerts': minor_alerts,
        'remediated': remediated,
        'investigating': investigating,
        'avg_detection_time_ms': float(avg_detection_time),
        'avg_response_time_ms': float(avg_response_time),
        'remediation_rate': float(remediated / total_alerts * 100) if total_alerts > 0 else 0
    }
