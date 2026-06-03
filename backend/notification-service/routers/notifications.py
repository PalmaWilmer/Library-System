from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.NotificationResponse)
def create_notification(notification: schemas.NotificationCreate, db: Session = Depends(get_db)):
    new_notif = models.Notification(**notification.model_dump())
    db.add(new_notif)
    db.commit()
    db.refresh(new_notif)
    
    # Simulate sending email/sms
    print(f"Sending {new_notif.type} to User {new_notif.user_id}: {new_notif.message}")
    
    return new_notif

@router.get("/", response_model=List[schemas.NotificationResponse])
def get_notifications(user_id: int = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(models.Notification)
    if user_id:
        query = query.filter(models.Notification.user_id == user_id)
    return query.offset(skip).limit(limit).all()
