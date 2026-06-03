from sqlalchemy import Column, Integer, String, Enum, DateTime
import enum
import datetime
from database import Base

class NotificationType(str, enum.Enum):
    recordatorio_devolucion = "recordatorio_devolucion"
    multa = "multa"
    reserva_disponible = "reserva_disponible"

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    type = Column(Enum(NotificationType), nullable=False)
    message = Column(String, nullable=False)
    sent_at = Column(DateTime, default=datetime.datetime.utcnow)
