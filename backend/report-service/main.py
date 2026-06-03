from fastapi import FastAPI
from routers import reports

app = FastAPI(title="Report Service", description="Library Reports and Statistics", version="1.0.0")

app.include_router(reports.router, prefix="/reports", tags=["reports"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
