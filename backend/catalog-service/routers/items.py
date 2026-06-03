from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import models, schemas
from database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.ItemResponse)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(models.Item).filter(models.Item.barcode == item.barcode).first()
    if db_item:
        raise HTTPException(status_code=400, detail="Item barcode already registered")
    if not item.book_id and not item.magazine_id:
        raise HTTPException(status_code=400, detail="Item must be associated with a book or magazine")
    new_item = models.Item(**item.model_dump())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@router.get("/", response_model=List[schemas.ItemResponse])
def get_items(
    skip: int = 0, limit: int = 100, 
    status: Optional[models.ItemStatus] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Item)
    if status:
        query = query.filter(models.Item.status == status)
    return query.offset(skip).limit(limit).all()

@router.put("/{item_id}/status", response_model=schemas.ItemResponse)
def update_item_status(item_id: int, status: models.ItemStatus, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item.status = status
    db.commit()
    db.refresh(item)
    return item
