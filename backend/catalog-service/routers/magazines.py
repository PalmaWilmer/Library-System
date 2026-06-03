from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.MagazineResponse)
def create_magazine(magazine: schemas.MagazineCreate, db: Session = Depends(get_db)):
    new_mag = models.Magazine(**magazine.model_dump())
    db.add(new_mag)
    db.commit()
    db.refresh(new_mag)
    return new_mag

@router.get("/", response_model=List[schemas.MagazineResponse])
def get_magazines(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Magazine).offset(skip).limit(limit).all()
