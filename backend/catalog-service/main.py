from fastapi import FastAPI
from database import engine
import models
from routers import books, items, magazines

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Catalog Service", description="Library Catalog Management", version="1.0.0")

app.include_router(books.router, prefix="/books", tags=["books"])
app.include_router(magazines.router, prefix="/magazines", tags=["magazines"])
app.include_router(items.router, prefix="/items", tags=["items"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
