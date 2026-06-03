from pydantic import BaseModel
from datetime import datetime
from models import NotificationType

class NotificationBase(BaseModel):
    user_id: int
    type: NotificationType
    message: str

class NotificationCreate(NotificationBase):
    pass

class NotificationResponse(NotificationBase):
    id: int
    sent_at: datetime

    class Config:
        from_attributes = True
