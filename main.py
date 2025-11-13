from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, Dict, Any
import json
from datetime import datetime
from services.tracking_service import TrackingService

app = FastAPI(
    title="Indonesia Shipping Tracker API",
    description="API untuk tracking resi pengiriman dari berbagai ekspedisi di Indonesia",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize tracking service
tracking_service = TrackingService()

@app.get("/")
async def root():
    return {
        "message": "Indonesia Shipping Tracker API",
        "version": "1.0.0",
        "supported_couriers": tracking_service.get_supported_couriers()
    }

@app.get("/couriers")
async def get_couriers():
    """Mendapatkan daftar ekspedisi yang didukung"""
    return {
        "success": True,
        "data": tracking_service.get_supported_couriers(),
        "message": "Daftar ekspedisi berhasil diambil"
    }

@app.post("/track")
async def track_package(request: Request):
    """
    Tracking resi pengiriman
    
    - **resi**: Nomor resi pengiriman
    - **courier**: Kode ekspedisi (jne, jnt, sicepat, dll)
    """
    try:
        body = await request.json()
        resi = body.get("resi")
        courier = body.get("courier")
        
        if not resi or not courier:
            raise HTTPException(status_code=400, detail="resi dan courier harus diisi")
        
        result = await tracking_service.track_package(resi, courier)
        
        return {
            "success": True,
            "data": result,
            "message": "Tracking berhasil",
            "timestamp": datetime.now().isoformat()
        }
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/track/{courier}/{resi}")
async def track_package_get(courier: str, resi: str):
    """
    Tracking resi pengiriman via GET method
    
    - **courier**: Kode ekspedisi
    - **resi**: Nomor resi pengiriman
    """
    try:
        result = await tracking_service.track_package(resi, courier)
        
        return {
            "success": True,
            "data": result,
            "message": "Tracking berhasil",
            "timestamp": datetime.now().isoformat()
        }
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)