from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import httpx
import datetime
from typing import List
import models, schemas
from database import get_db
import os

router = APIRouter()

CATALOG_SERVICE_URL = os.getenv("CATALOG_SERVICE_URL", "http://catalog-service:8000")

@router.post("/", response_model=schemas.LoanResponse)
async def create_loan(loan: schemas.LoanCreate, db: Session = Depends(get_db)):
    if loan.loan_duration_days not in [1, 8]:
        raise HTTPException(status_code=400, detail="Duration must be 1 or 8 days")
        
    due_date = datetime.datetime.utcnow() + datetime.timedelta(days=loan.loan_duration_days)
    
    new_loan = models.Loan(
        user_id=loan.user_id,
        item_id=loan.item_id,
        due_date=due_date,
        status=models.LoanStatus.activo
    )
    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)
    
    try:
        async with httpx.AsyncClient() as client:
            await client.put(f"{CATALOG_SERVICE_URL}/items/{loan.item_id}/status?status=prestado")
    except Exception as e:
        print(f"Failed to update catalog: {e}")
        
    return new_loan

@router.get("/", response_model=List[schemas.LoanResponse])
def get_loans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Loan).offset(skip).limit(limit).all()

@router.post("/{loan_id}/return", response_model=schemas.LoanResponse)
async def return_loan(loan_id: int, return_data: schemas.ReturnCreate, db: Session = Depends(get_db)):
    loan = db.query(models.Loan).filter(models.Loan.id == loan_id).first()
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")
    if loan.status != models.LoanStatus.activo:
        raise HTTPException(status_code=400, detail="Loan is not active")
        
    loan.return_date = datetime.datetime.utcnow()
    loan.status = models.LoanStatus.devuelto
    loan.observations = return_data.observations
    
    if loan.return_date > loan.due_date:
        days_late = (loan.return_date - loan.due_date).days
        loan.fine_amount = max(1.0, float(days_late * 5.0)) 
        
    db.commit()
    db.refresh(loan)
    
    try:
        async with httpx.AsyncClient() as client:
            await client.put(f"{CATALOG_SERVICE_URL}/items/{loan.item_id}/status?status=disponible")
    except Exception as e:
        print(f"Failed to update catalog: {e}")

    return loan
