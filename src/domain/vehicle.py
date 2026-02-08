from dataclasses import dataclass

@dataclass
class VehicleProfile:
    v_type: str
    capacity: float
    avg_speed: float
    fuel_cost_km: float

# Constants as per assignment requirements
FLEET_PROFILES = {
    "HEAVY_TRUCK": VehicleProfile("truck", 2000, 35, 0.40),
    "MEDIUM_VAN": VehicleProfile("van", 800, 50, 0.25),
    "LIGHT_BIKE": VehicleProfile("bike", 150, 60, 0.08)
}