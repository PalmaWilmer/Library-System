from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from models import LoanStatus, ReservationStatus

class LoanBase(BaseModel):
    user_id: int
    item_id: int
    due_date: datetime

class LoanCreate(BaseModel):
    user_id: int
    item_id: int
    loan_duration_days: int 

class LoanResponse(LoanBase):
    id: int
    loan_date: datetime
    return_date: Optional[datetime] = None
    status: LoanStatus
    fine_amount: float
    observations: Optional[str] = None
    
    class Config:
        from_attributes = True

class ReturnCreate(BaseModel):
    observations: Optional[str] = None

class ReservationBase(BaseModel):
    user_id: int
    item_id: int

class ReservationCreate(ReservationBase):
    pass

class ReservationResponse(ReservationBase):
    id: int
    reservation_date: datetime
    status: ReservationStatus

    class Config:
        from_attributes = True
