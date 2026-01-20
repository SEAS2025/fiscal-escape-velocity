from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import os

app = FastAPI()

# Enable CORS for local testing and production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. THE MATH ENGINE
@app.get("/simulate")
async def simulate(r: float, g: float, s: float, black_swan: bool = False):
    # 2026 Fiscal Constants
    debt = 38.45 
    base_rev = 4.9 
    
    # Friction Logic: Lower stability (s) increases the "Chaos Premium"
    friction = (100 - s) / 20 
    energy_drag = 2.5 if black_swan else 0.0
    
    net_growth = g - friction - energy_drag
    accel = r - net_growth
    
    # Calculate the "Vertical Wall" (Interest > 45% of Revenue)
    months_to_wall = 60
    for m in range(1, 120):
        projected_interest = (debt * (r/100)) / 12
        if projected_interest > (base_rev / 12) * 0.45:
            months_to_wall = m
            break
            
    wall_date = f"20{26 + months_to_wall//12} Q{(months_to_wall%12)//3 + 1}"
    
    return {
        "wall_date": wall_date if months_to_wall < 120 else "ESCAPE VELOCITY",
        "acceleration": round(accel, 2),
        "status": "CRITICAL" if accel > 3 else "STABLE"
    }

# 2. THE FRONTEND PROVIDER
@app.get("/")
async def serve_frontend():
    # This looks "up" one level from the backend folder into the frontend folder
    frontend_path = os.path.join(os.getcwd(), "..", "frontend", "index.html")
    
    # Fallback if the folder structure is flat on Railway
    if not os.path.exists(frontend_path):
        frontend_path = os.path.join(os.getcwd(), "frontend", "index.html")
        
    return FileResponse(frontend_path)