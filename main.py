from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"])

@app.get("/simulate")
async def simulate(r: float, g: float, stability: float, black_swan: bool = False):
    # 2026 Live Constants
    debt = 38.45 
    base_rev = 4.9 # Trillions
    
    # 2026 Friction Logic
    # Higher stability index = lower friction. 
    friction = (100 - stability) / 20  # Max 5% drag
    
    # Black Swan: 2026 Grid Failure Scenario
    energy_drag = 2.5 if black_swan else 0.0
    
    effective_growth = g - friction - energy_drag
    accel = r - effective_growth
    
    # Predict the Wall
    # Threshold: Interest > 40% of Federal Revenue
    months_to_wall = 60 # Default max
    for m in range(1, 120):
        current_interest = (debt * (r/100)) / 12
        # If interest exceeds the 'safe' revenue threshold
        if current_interest > (base_rev / 12) * 0.45:
            months_to_wall = m
            break
            
    wall_date = f"20{26 + months_to_wall//12} Q{(months_to_wall%12)//3 + 1}"
    
    return {
        "wall_date": wall_date if months_to_wall < 120 else "STABLE",
        "acceleration": round(accel, 2),
        "risk_level": "CRITICAL" if accel > 3 else "MODERATE"
    }

# requirements.txt: fastapi, uvicorn
