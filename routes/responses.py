from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.response import Response

router = APIRouter(prefix="/api/responses", tags=["responses"])

@router.get("/")
async def get_responses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    responses = db.query(Response).offset(skip).limit(limit).all()
    return [response.to_dict() for response in responses]

@router.get("/{response_id}")
async def get_response(response_id: str, db: Session = Depends(get_db)):
    response = db.query(Response).filter(Response.id == response_id).first()
    if not response:
        raise HTTPException(status_code=404, detail="Response not found")
    return response.to_dict()

@router.get("/alert/{alert_id}")
async def get_responses_by_alert(alert_id: str, db: Session = Depends(get_db)):
    responses = db.query(Response).filter(Response.alert_id == alert_id).all()
    return [response.to_dict() for response in responses]
