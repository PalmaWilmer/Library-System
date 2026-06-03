from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
import enum
import datetime
from database import Base

class LoanStatus(str, enum.Enum):
    activo = "activo"
    devuelto = "devuelto"
    vencido = "vencido"

class ReservationStatus(str, enum.Enum):
    pendiente = "pendiente"
    cumplida = "cumplida"
    cancelada = "cancelada"

class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True) 
    item_id = Column(Integer, nullable=False, index=True) 
    
    loan_date = Column(DateTime, default=datetime.datetime.utcnow)
    due_date = Column(DateTime, nullable=False)
    return_date = Column(DateTime, nullable=True)
    
    status = Column(Enum(LoanStatus), default=LoanStatus.activo)
    fine_amount = Column(Float, default=0.0)
    observations = Column(String, nullable=True) 

class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    item_id = Column(Integer, nullable=False, index=True)
    
    reservation_date = Column(DateTime, default=datetime.datetime.utcnow)
    status = Column(Enum(ReservationStatus), default=ReservationStatus.pendiente)
