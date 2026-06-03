from fastapi import FastAPI
from database import engine
import models
from routers import loans, reservations

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Loan Service", description="Library Loan and Reservation Management", version="1.0.0")

app.include_router(loans.router, prefix="/loans", tags=["loans"])
app.include_router(reservations.router, prefix="/reservations", tags=["reservations"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
