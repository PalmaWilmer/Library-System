from fastapi import APIRouter, HTTPException
import httpx
import os

router = APIRouter()

CATALOG_SERVICE_URL = os.getenv("CATALOG_SERVICE_URL", "http://catalog-service:8000")
LOAN_SERVICE_URL = os.getenv("LOAN_SERVICE_URL", "http://loan-service:8000")

@router.get("/active-loans")
async def get_active_loans():
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{LOAN_SERVICE_URL}/loans/")
            loans = response.json()
            active = [l for l in loans if l["status"] == "activo"]
            return {"active_loans": len(active), "data": active}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/inventory-status")
async def get_inventory_status():
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{CATALOG_SERVICE_URL}/items/")
            items = response.json()
            
            disponible = len([i for i in items if i["status"] == "disponible"])
            prestado = len([i for i in items if i["status"] == "prestado"])
            perdido = len([i for i in items if i["status"] == "perdido"])
            
            return {
                "total": len(items),
                "disponible": disponible,
                "prestado": prestado,
                "perdido": perdido
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
