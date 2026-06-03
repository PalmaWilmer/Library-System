from fastapi import FastAPI
from database import engine
import models
from routers import users

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth Service", description="Authentication and User Management for Library System", version="1.0.0")

app.include_router(users.router, tags=["users"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
