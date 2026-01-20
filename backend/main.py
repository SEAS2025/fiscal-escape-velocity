import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

app = FastAPI()

# Enable CORS so the browser doesn't block your frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 1. THE MATH ENGINE ---
@app.get("/simulate")
async def simulate(r: float, g: float, s: float, black_swan: bool = False):
    """
    r = Interest Rate (%)
    g = GDP Growth (%)
    s = Stability Score (0-100)
    """
    # 2026 Fiscal Data Points
    debt_mass = 38.45  # Trillions
    revenue_base = 4.9 # Trillions
    
    # Chaos Logic
    stability_friction = (100 - s) / 25
    swan_event = 2.5 if black_swan else 0.0
    
    real_growth = g - stability_friction - swan_event
    acceleration = r - real_growth
    
    # Calculate "Vertical Wall" (Interest > 45% of Rev)
    months = 120 # Cap at 10 years
    wall_date = "ESCAPE VELOCITY"
    
    for m in range(1, 121):
        # Simplified monthly debt growth check
        projected_interest_monthly = (debt_mass * (r/100)) / 12
        monthly_rev = (revenue_base / 12)
        
        if projected_interest_monthly > (monthly_rev * 0.45):
            wall_date = f"20{26 + m//12} Q{(m%12)//3 + 1}"
            break
            
    return {
        "wall_date": wall_date,
        "acceleration": f"{round(acceleration