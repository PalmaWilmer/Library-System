from fastapi import FastAPI
from database import engine
import models
from routers import notifications

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Notification Service", description="Library Notifications", version="1.0.0")

app.include_router(notifications.router, prefix="/notifications", tags=["notifications"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
